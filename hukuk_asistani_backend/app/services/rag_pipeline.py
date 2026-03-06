"""
Retrieval-Augmented Generation pipeline.
Belge yükleme, vektörleştirme ve soru-cevap akışını yönetir.
"""
import asyncio
import json
from pathlib import Path
from typing import AsyncIterator

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings
from app.core.logging_config import logger
from app.models.chat import ChatRequest, SourceReference
from app.services.embedding_service import EmbeddingService
from app.services.llm_service import LlmService
from app.services.vectorstore_service import VectorStoreService
from app.utils.document_parsers import ParserRegistry
from app.utils.prompt_templates import RAG_QUERY_PROMPT
from app.utils.text_splitter import clean_legal_text


class RagPipeline:
    """RAG pipeline — tüm iş mantığının merkezi."""

    def __init__(
        self,
        embedding_svc: EmbeddingService,
        vectorstore_svc: VectorStoreService,
        llm_svc: LlmService,
    ):
        self.embedding_svc = embedding_svc
        self.vectorstore_svc = vectorstore_svc
        self.llm_svc = llm_svc
        self.parser_registry = ParserRegistry()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP,
            separators=[
                "\n\n\n",
                "\n\n",
                "\nMADDE ",
                "\nMadde ",
                "\n",
                ". ",
                " ",
            ],
        )

    async def ingest_document(self, file_path: Path) -> dict:
        """Dosyayı oku, parçala, vektörleştir ve ChromaDB'ye kaydet."""

        # 1. Uygun parser'ı bul (factory pattern)
        parser = self.parser_registry.get_parser(file_path)
        parsed_doc = await asyncio.to_thread(parser.parse, file_path)

        # 2. Metni temizle ve parçalara böl
        cleaned_text = clean_legal_text(parsed_doc.raw_text)
        chunks = self.text_splitter.create_documents(
            texts=[cleaned_text],
            metadatas=[
                {
                    "source": parsed_doc.file_name,
                    "total_pages": parsed_doc.total_pages,
                    **parsed_doc.metadata,
                }
            ],
        )

        # 3. Vektörleştir ve kaydet
        doc_id = await self.vectorstore_svc.add_documents(
            chunks, collection_name=settings.CHROMA_COLLECTION_NAME
        )

        logger.info(
            f"Belge işlendi: {parsed_doc.file_name} → {len(chunks)} chunk"
        )
        return {
            "doc_id": doc_id,
            "chunk_count": len(chunks),
            "pages": parsed_doc.total_pages,
            "file_name": parsed_doc.file_name,
        }

    async def stream_answer(
        self,
        request: ChatRequest,
        session_id: str,
    ) -> AsyncIterator[str]:
        """
        SSE uyumlu streaming yanıt üretir.
        Her token geldiğinde yield eder.
        """
        # 1. İlgili chunk'ları bul
        filter_dict = None
        if request.document_name:
            filter_dict = {"source": request.document_name}

        relevant_chunks = await self.vectorstore_svc.similarity_search(
            query=request.question,
            k=settings.TOP_K_RESULTS,
            collection_name=settings.CHROMA_COLLECTION_NAME,
            filter=filter_dict,
        )

        # 2. Context oluştur + kaynak referansları hazırla
        context = self._build_context(relevant_chunks)
        sources = self._extract_sources(relevant_chunks)

        # 3. LLM'e gönder ve stream et
        prompt = RAG_QUERY_PROMPT.format_messages(
            context=context,
            chat_history=request.chat_history or "",
            question=request.question,
        )

        async for token in self.llm_svc.stream(prompt):
            yield token

        # 4. Kaynak referanslarını son event olarak gönder
        yield f"\n\n__SOURCES__{json.dumps([s.model_dump() for s in sources], ensure_ascii=False)}"

    async def get_answer(
        self,
        request: ChatRequest,
    ) -> tuple[str, list[SourceReference]]:
        """Non-streaming yanıt üretir."""
        filter_dict = None
        if request.document_name:
            filter_dict = {"source": request.document_name}

        relevant_chunks = await self.vectorstore_svc.similarity_search(
            query=request.question,
            k=settings.TOP_K_RESULTS,
            collection_name=settings.CHROMA_COLLECTION_NAME,
            filter=filter_dict,
        )

        context = self._build_context(relevant_chunks)
        sources = self._extract_sources(relevant_chunks)

        prompt = RAG_QUERY_PROMPT.format_messages(
            context=context,
            chat_history=request.chat_history or "",
            question=request.question,
        )

        # Prompt'u string'e çevir
        prompt_str = "\n".join(msg.content for msg in prompt)
        answer = await self.llm_svc.generate(prompt_str)

        return answer, sources

    def _build_context(self, chunks: list) -> str:
        """Chunk'ları numaralı context string'e çevirir."""
        if not chunks:
            return "Belge parçası bulunamadı."

        parts = []
        for i, chunk in enumerate(chunks, 1):
            source = chunk.metadata.get("source", "Bilinmeyen")
            parts.append(f"[{i}] Kaynak: {source}\n{chunk.page_content}")
        return "\n\n---\n\n".join(parts)

    def _extract_sources(self, chunks: list) -> list[SourceReference]:
        """Chunk metadata'sından kaynak referansları oluşturur."""
        seen: set[str] = set()
        sources: list[SourceReference] = []
        for chunk in chunks:
            key = f"{chunk.metadata.get('source')}_{chunk.metadata.get('page', 0)}"
            if key not in seen:
                seen.add(key)
                sources.append(
                    SourceReference(
                        file_name=chunk.metadata.get("source", ""),
                        page=chunk.metadata.get("page", 0),
                        relevance_score=chunk.metadata.get("score", 0.0),
                    )
                )
        return sources
