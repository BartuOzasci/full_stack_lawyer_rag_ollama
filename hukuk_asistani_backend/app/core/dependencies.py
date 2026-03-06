"""
FastAPI Depends() bağımlılık enjeksiyonu.
Tüm servisler burada oluşturulur ve endpoint'lere enjekte edilir.
"""
from functools import lru_cache

from app.services.embedding_service import EmbeddingService
from app.services.vectorstore_service import VectorStoreService
from app.services.llm_service import LlmService
from app.services.rag_pipeline import RagPipeline
from app.services.session_service import SessionService


@lru_cache()
def get_embedding_service() -> EmbeddingService:
    """Embedding servisi — singleton olarak döner."""
    return EmbeddingService()


@lru_cache()
def get_vectorstore_service() -> VectorStoreService:
    """VectorStore servisi — ChromaDB bağlantısı."""
    embedding_svc = get_embedding_service()
    return VectorStoreService(embedding_service=embedding_svc)


@lru_cache()
def get_llm_service() -> LlmService:
    """LLM servisi — Ollama bağlantısı."""
    return LlmService()


@lru_cache()
def get_session_service() -> SessionService:
    """Session servisi — sohbet geçmişi yönetimi."""
    return SessionService()


def get_rag_pipeline() -> RagPipeline:
    """RAG pipeline — her istek için dependency injection."""
    return RagPipeline(
        embedding_svc=get_embedding_service(),
        vectorstore_svc=get_vectorstore_service(),
        llm_svc=get_llm_service(),
    )
