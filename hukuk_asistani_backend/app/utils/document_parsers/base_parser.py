"""
Tüm dosya okuyucuların uyması gereken arayüz.
Yeni format eklemek için sadece bu sınıfı genişletmek yeterli.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class ParsedDocument:
    """Parser çıktısının standart formatı."""

    file_name: str
    total_pages: int
    raw_text: str  # Tüm metin birleşik
    pages: list[dict[str, Any]]  # [{"page": 1, "text": "...", "metadata": {}}]
    metadata: dict[str, Any] = field(default_factory=dict)  # Dosya meta verileri


class BaseDocumentParser(ABC):
    """Tüm parser'ların implement etmesi gereken interface."""

    @abstractmethod
    def can_parse(self, file_path: Path) -> bool:
        """Bu parser verilen dosyayı işleyebilir mi?"""
        ...

    @abstractmethod
    def parse(self, file_path: Path) -> ParsedDocument:
        """Dosyayı oku ve standart formata çevir."""
        ...

    def validate_file(self, file_path: Path) -> None:
        """Dosya varlık ve erişim kontrolü (SHARED logic)."""
        if not file_path.exists():
            raise FileNotFoundError(f"Dosya bulunamadı: {file_path}")
        if not file_path.is_file():
            raise ValueError(f"Geçerli bir dosya değil: {file_path}")
