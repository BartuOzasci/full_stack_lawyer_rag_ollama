"""
Hukuki metin için özel metin bölücü.
Semantic chunking — cümle ve paragraf bütünlüğünü korur.
"""
import re

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings


def create_legal_text_splitter() -> RecursiveCharacterTextSplitter:
    """Hukuki metinler için optimize edilmiş splitter oluşturur."""
    return RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        separators=[
            "\n\n\n",  # Bölüm ayracı
            "\n\n",  # Paragraf ayracı
            "\nMADDE ",  # Kanun madde başlıkları
            "\nMadde ",
            "\n",  # Satır sonu
            ". ",  # Cümle sonu
            " ",  # Kelime ayracı
        ],
        length_function=len,
        is_separator_regex=False,
    )


def clean_legal_text(text: str) -> str:
    """Hukuki metinleri temizler — gereksiz boşluklar, sayfa numaraları vb."""
    # Fazla boşlukları temizle
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Sayfa numaralarını kaldır
    text = re.sub(r"\n\s*-?\s*\d+\s*-?\s*\n", "\n", text)
    # Başındaki/sonundaki boşlukları temizle
    text = text.strip()
    return text
