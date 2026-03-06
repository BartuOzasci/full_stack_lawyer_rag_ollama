"""
PDF dosya okuyucu.
PyMuPDF (fitz) kütüphanesini kullanarak PDF'lerden metin çıkarır.
"""
from pathlib import Path

import fitz  # PyMuPDF

from app.utils.document_parsers.base_parser import BaseDocumentParser, ParsedDocument


class PdfParser(BaseDocumentParser):
    """PyMuPDF tabanlı PDF okuyucu."""

    SUPPORTED_EXTENSIONS = {".pdf"}

    def can_parse(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS

    def parse(self, file_path: Path) -> ParsedDocument:
        self.validate_file(file_path)

        pages = []
        all_text_parts = []

        with fitz.open(str(file_path)) as doc:
            for page_num, page in enumerate(doc, start=1):
                text = page.get_text("text").strip()
                pages.append(
                    {
                        "page": page_num,
                        "text": text,
                        "metadata": {
                            "width": page.rect.width,
                            "height": page.rect.height,
                        },
                    }
                )
                all_text_parts.append(text)

        metadata = {}
        if doc.metadata:
            metadata = {
                "title": doc.metadata.get("title", ""),
                "author": doc.metadata.get("author", ""),
                "subject": doc.metadata.get("subject", ""),
                "creator": doc.metadata.get("creator", ""),
            }

        return ParsedDocument(
            file_name=file_path.name,
            total_pages=len(pages),
            raw_text="\n\n".join(all_text_parts),
            pages=pages,
            metadata={"format": "PDF", **metadata},
        )
