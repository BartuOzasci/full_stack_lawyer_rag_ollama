"""
Dosya yükleme öncesi doğrulama.
MIME type ve boyut kontrolü yapar.
"""
from pathlib import Path

from app.core.config import settings
from app.core.exceptions import FileTooLargeError, UnsupportedFileTypeError


def validate_file_extension(file_name: str) -> None:
    """Dosya uzantısını kontrol eder."""
    ext = Path(file_name).suffix.lower()
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise UnsupportedFileTypeError(
            f"Desteklenmeyen dosya tipi: {ext}. "
            f"İzin verilenler: {', '.join(settings.ALLOWED_EXTENSIONS)}"
        )


def validate_file_size(file_size_bytes: int) -> None:
    """Dosya boyutunu kontrol eder."""
    max_bytes = settings.MAX_FILE_SIZE_MB * 1024 * 1024
    if file_size_bytes > max_bytes:
        raise FileTooLargeError(
            f"Dosya boyutu ({file_size_bytes / 1024 / 1024:.1f} MB) "
            f"izin verilen sınırı ({settings.MAX_FILE_SIZE_MB} MB) aşıyor."
        )


def get_file_extension(file_name: str) -> str:
    """Dosyanın uzantısını döndürür (nokta dahil, küçük harf)."""
    return Path(file_name).suffix.lower()
