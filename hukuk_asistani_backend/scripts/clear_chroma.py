"""
ChromaDB koleksiyonunu temizle.
Geliştirme sırasında vektör veritabanını sıfırlamak için kullanılır.
Kullanım: python -m scripts.clear_chroma
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import chromadb
from app.core.config import settings
from app.core.logging_config import logger


def clear():
    """ChromaDB koleksiyonunu sil."""
    client = chromadb.PersistentClient(path=str(settings.CHROMA_PERSIST_DIR))

    try:
        client.delete_collection(settings.CHROMA_COLLECTION_NAME)
        logger.info(f"✅ Koleksiyon silindi: {settings.CHROMA_COLLECTION_NAME}")
    except Exception as e:
        logger.warning(f"Koleksiyon silinemedi (zaten yok olabilir): {e}")

    logger.info("ChromaDB temizleme tamamlandı.")


if __name__ == "__main__":
    clear()
