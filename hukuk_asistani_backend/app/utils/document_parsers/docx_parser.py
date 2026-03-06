"""
DOCX (Word) dosya okuyucu.
python-docx kütüphanesini kullanarak Word belgelerinden metin çıkarır.
"""
from pathlib import Path

from docx import Document as DocxDocument

from app.utils.document_parsers.base_parser import BaseDocumentParser, ParsedDocument


class DocxParser(BaseDocumentParser):
    """python-docx tabanlı Word okuyucu."""

    SUPPORTED_EXTENSIONS = {".docx"}

    def can_parse(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS

    def parse(self, file_path: Path) -> ParsedDocument:
        self.validate_file(file_path)

        doc = DocxDocument(str(file_path))

        all_text_parts = []
        pages = []

        # DOCX'te gerçek sayfa bilgisi yoktur — paragrafları tek sayfa olarak toplarız
        paragraphs_text = []
        for para in doc.paragraphs:
            text = para.text.strip()
            if text:
                paragraphs_text.append(text)

        full_text = "\n".join(paragraphs_text)
        all_text_parts.append(full_text)

        pages.append(
            {
                "page": 1,
                "text": full_text,
                "metadata": {"paragraph_count": len(paragraphs_text)},
            }
        )

        # Tablo içeriklerini de ekle
        for table_idx, table in enumerate(doc.tables):
            table_text_parts = []
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells)
                if row_text.strip():
                    table_text_parts.append(row_text)
            if table_text_parts:
                table_text = "\n".join(table_text_parts)
                all_text_parts.append(f"\n[Tablo {table_idx + 1}]\n{table_text}")

        # Meta veri
        metadata = {"format": "DOCX"}
        core_props = doc.core_properties
        if core_props:
            metadata.update(
                {
                    "title": core_props.title or "",
                    "author": core_props.author or "",
                    "subject": core_props.subject or "",
                }
            )

        return ParsedDocument(
            file_name=file_path.name,
            total_pages=1,  # DOCX'te sayfa kavramı yok
            raw_text="\n\n".join(all_text_parts),
            pages=pages,
            metadata=metadata,
        )
