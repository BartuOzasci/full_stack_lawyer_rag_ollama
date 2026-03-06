"""
Başlangıç belgelerini vektör DB'ye yükle.
Kullanım: python -m scripts.seed_vectorstore
"""
import asyncio
import sys
from pathlib import Path

# Proje kökünü sys.path'a ekle
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.config import settings
from app.core.dependencies import get_rag_pipeline
from app.core.logging_config import logger


async def seed():
    """Uploads klasöründeki tüm belgeleri işle."""
    upload_dir = settings.UPLOAD_DIR
    if not upload_dir.exists():
        logger.warning(f"Upload dizini bulunamadı: {upload_dir}")
        return

    pipeline = get_rag_pipeline()
    files = list(upload_dir.glob("*"))

    if not files:
        logger.info("Yüklenecek dosya bulunamadı.")
        return

    for file_path in files:
        if file_path.suffix.lower() in settings.ALLOWED_EXTENSIONS:
            try:
                result = await pipeline.ingest_document(file_path)
                logger.info(
                    f"✅ {file_path.name} → {result['chunk_count']} chunk"
                )
            except Exception as e:
                logger.error(f"❌ {file_path.name} → {e}")

    logger.info("Seed işlemi tamamlandı.")


if __name__ == "__main__":
    asyncio.run(seed())
