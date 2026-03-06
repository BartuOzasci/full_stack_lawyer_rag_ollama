"""
Embedding model yönetimi — Singleton pattern.
Model bir kez yüklenir, tüm istekler paylaşır.
"""
import threading

from langchain_huggingface import HuggingFaceEmbeddings

from app.core.config import settings
from app.core.exceptions import EmbeddingError
from app.core.logging_config import logger
from app.services.base_service import BaseService


class EmbeddingService(BaseService):
    """Embedding model singleton servisi."""

    _instance = None
    _lock = threading.Lock()
    _model: HuggingFaceEmbeddings | None = None

    def __new__(cls) -> "EmbeddingService":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if not hasattr(self, "_initialized"):
            super().__init__()
            self._initialized = True

    def get_model(self) -> HuggingFaceEmbeddings:
        """Embedding modelini lazy-load ile döndürür."""
        if self._model is None:
            with self._lock:
                if self._model is None:
                    try:
                        logger.info(
                            f"Embedding modeli yükleniyor: {settings.EMBEDDING_MODEL}"
                        )
                        self._model = HuggingFaceEmbeddings(
                            model_name=settings.EMBEDDING_MODEL,
                            model_kwargs={"device": settings.EMBEDDING_DEVICE},
                            encode_kwargs={"normalize_embeddings": True},
                        )
                        logger.info("Embedding modeli başarıyla yüklendi.")
                    except Exception as e:
                        logger.error(f"Embedding modeli yüklenemedi: {e}")
                        raise EmbeddingError(
                            f"Embedding modeli yüklenemedi: {e}"
                        ) from e
        return self._model

    def embed_text(self, text: str) -> list[float]:
        """Tek bir metni vektöre çevirir."""
        model = self.get_model()
        return model.embed_query(text)

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Birden fazla metni vektöre çevirir."""
        model = self.get_model()
        return model.embed_documents(texts)

    async def health_check(self) -> bool:
        """Embedding modeli yüklü ve çalışıyor mu?"""
        try:
            self.embed_text("test")
            return True
        except Exception:
            return False
