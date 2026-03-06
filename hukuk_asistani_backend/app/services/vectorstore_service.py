"""
ChromaDB vektör veritabanı servisi.
Belge ekleme, arama ve silme operasyonları.
"""
import uuid
from typing import Any, Optional

import chromadb
from chromadb.config import Settings as ChromaSettings
from langchain_chroma import Chroma

from app.core.config import settings
from app.core.exceptions import DocumentNotFoundError
from app.core.logging_config import logger
from app.services.base_service import BaseService
from app.services.embedding_service import EmbeddingService


class VectorStoreService(BaseService):
    """ChromaDB CRUD operasyonları servisi."""

    def __init__(self, embedding_service: EmbeddingService) -> None:
        super().__init__()
        self.embedding_service = embedding_service

        # ChromaDB persistent client
        self._client = chromadb.PersistentClient(
            path=str(settings.CHROMA_PERSIST_DIR),
            settings=ChromaSettings(anonymized_telemetry=False),
        )

        logger.info(f"ChromaDB başlatıldı: {settings.CHROMA_PERSIST_DIR}")

    def _get_langchain_store(
        self, collection_name: str | None = None
    ) -> Chroma:
        """LangChain Chroma wrapper'ı döndürür."""
        return Chroma(
            client=self._client,
            collection_name=collection_name or settings.CHROMA_COLLECTION_NAME,
            embedding_function=self.embedding_service.get_model(),
        )

    async def add_documents(
        self,
        chunks: list[Any],
        collection_name: str | None = None,
    ) -> str:
        """Belge chunk'larını ChromaDB'ye ekler. Döküman ID'si döndürür."""
        doc_id = str(uuid.uuid4())
        store = self._get_langchain_store(collection_name)

        # Her chunk'a doc_id ekle
        for chunk in chunks:
            chunk.metadata["doc_id"] = doc_id

        store.add_documents(chunks)
        logger.info(f"ChromaDB'ye {len(chunks)} chunk eklendi (doc_id={doc_id})")
        return doc_id

    async def similarity_search(
        self,
        query: str,
        k: int = 5,
        collection_name: str | None = None,
        filter: Optional[dict] = None,
    ) -> list[Any]:
        """Sorguya en benzer chunk'ları döndürür."""
        store = self._get_langchain_store(collection_name)

        kwargs: dict[str, Any] = {"k": k}
        if filter:
            kwargs["filter"] = filter

        results = store.similarity_search_with_relevance_scores(query, **kwargs)

        # Score'u metadata'ya ekle
        docs = []
        for doc, score in results:
            doc.metadata["score"] = round(score, 4)
            docs.append(doc)

        return docs

    async def delete_document(
        self,
        doc_id: str,
        collection_name: str | None = None,
    ) -> int:
        """doc_id'ye ait tüm chunk'ları siler. Silinen chunk sayısını döndürür."""
        col_name = collection_name or settings.CHROMA_COLLECTION_NAME
        collection = self._client.get_collection(col_name)

        # doc_id ile eşleşen chunk'ları bul
        results = collection.get(where={"doc_id": doc_id})
        if not results["ids"]:
            raise DocumentNotFoundError(f"Belge bulunamadı: {doc_id}")

        count = len(results["ids"])
        collection.delete(ids=results["ids"])
        logger.info(f"ChromaDB'den {count} chunk silindi (doc_id={doc_id})")
        return count

    async def list_documents(
        self, collection_name: str | None = None
    ) -> list[dict[str, Any]]:
        """Koleksiyondaki tüm benzersiz belgeleri listeler."""
        col_name = collection_name or settings.CHROMA_COLLECTION_NAME

        try:
            collection = self._client.get_collection(col_name)
        except Exception:
            return []

        results = collection.get(include=["metadatas"])

        # Benzersiz doc_id'leri topla
        seen: dict[str, dict] = {}
        for meta in results.get("metadatas", []):
            if not meta:
                continue
            doc_id = meta.get("doc_id", "unknown")
            if doc_id not in seen:
                seen[doc_id] = {
                    "doc_id": doc_id,
                    "source": meta.get("source", "Bilinmeyen"),
                    "total_pages": meta.get("total_pages", 0),
                    "chunk_count": 0,
                }
            seen[doc_id]["chunk_count"] += 1

        return list(seen.values())

    async def get_collection_stats(
        self, collection_name: str | None = None
    ) -> dict[str, Any]:
        """Koleksiyon istatistiklerini döndürür."""
        col_name = collection_name or settings.CHROMA_COLLECTION_NAME
        try:
            collection = self._client.get_collection(col_name)
            return {
                "collection_name": col_name,
                "document_count": collection.count(),
            }
        except Exception:
            return {"collection_name": col_name, "document_count": 0}

    async def clear_all(self, collection_name: str | None = None) -> int:
        """Koleksiyondaki tüm belgeleri sil. Silinen chunk sayısını döndürür."""
        col_name = collection_name or settings.CHROMA_COLLECTION_NAME
        try:
            collection = self._client.get_collection(col_name)
            count = collection.count()
            self._client.delete_collection(col_name)
            # Koleksiyonu yeniden oluştur (boş)
            self._client.get_or_create_collection(col_name)
            logger.info(f"ChromaDB koleksiyonu temizlendi: {col_name} ({count} chunk silindi)")
            return count
        except Exception as e:
            logger.warning(f"Koleksiyon temizlenirken hata: {e}")
            return 0

    async def health_check(self) -> bool:
        """ChromaDB bağlantısı çalışıyor mu?"""
        try:
            self._client.heartbeat()
            return True
        except Exception:
            return False
