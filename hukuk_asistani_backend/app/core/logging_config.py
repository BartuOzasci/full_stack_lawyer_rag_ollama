"""
Yapılandırılmış JSON loglama.
Tüm modüller bu logger'ı import ederek kullanır.
"""
import sys
from loguru import logger

from app.core.config import settings

# Varsayılan loguru logger'ını kaldır
logger.remove()

# Konsol çıktısı — renkli, okunabilir
logger.add(
    sys.stdout,
    level="DEBUG" if settings.DEBUG else "INFO",
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> — "
        "<level>{message}</level>"
    ),
    colorize=True,
)

# Dosya çıktısı — JSON formatında, rotasyonlu
logger.add(
    "logs/app_{time:YYYY-MM-DD}.log",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} — {message}",
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    encoding="utf-8",
)

__all__ = ["logger"]
