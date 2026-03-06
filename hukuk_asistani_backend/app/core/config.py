"""
Uygulama genelindeki tüm yapılandırma değerleri.
Değerler .env dosyasından veya ortam değişkenlerinden okunur.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    # Uygulama
    APP_NAME: str = "Hukuk Asistanı"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # Sunucu
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    ALLOWED_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"]

    # Ollama / LLM
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "qwen2.5:7b"
    LLM_TEMPERATURE: float = 0.1  # Hukuki kesinlik için düşük tutulur
    LLM_CONTEXT_WINDOW: int = 8192

    # Embedding
    EMBEDDING_MODEL: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    EMBEDDING_DEVICE: str = "cpu"  # "cuda" varsa GPU kullanır

    # ChromaDB
    CHROMA_PERSIST_DIR: Path = BASE_DIR / "app" / "db" / "chroma_store"
    CHROMA_COLLECTION_NAME: str = "hukuk_belgeleri"

    # RAG Parametreleri
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    TOP_K_RESULTS: int = 5  # Her sorgu için kaç chunk getirilsin

    # Dosya Yükleme
    MAX_FILE_SIZE_MB: int = 50
    ALLOWED_EXTENSIONS: set[str] = {".pdf", ".docx", ".udf"}
    UPLOAD_DIR: Path = BASE_DIR / "uploads"

    # Session
    SESSION_DIR: Path = BASE_DIR / "app" / "db" / "sessions"
    MAX_HISTORY_LENGTH: int = 20  # Hafızada tutulan max mesaj sayısı

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


# Singleton — uygulama genelinde tek instance
settings = Settings()
