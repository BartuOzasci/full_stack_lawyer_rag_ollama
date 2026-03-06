"""
UYAP UDF dosya okuyucu.
UDF formatı: ZIP içinde XML dosyaları bulunur.
Bu modül, avukatların UYAP'tan indirdiği dava dosyalarını
doğrudan sisteme yüklemesine olanak tanır.
"""
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from app.utils.document_parsers.base_parser import BaseDocumentParser, ParsedDocument

# UDF XML namespace — UYAP'ın kullandığı standart
UDF_NAMESPACE = {"udf": "http://www.uyap.gov.tr/udf"}


class UdfParser(BaseDocumentParser):
    """UYAP UDF formatı okuyucu."""

    SUPPORTED_EXTENSIONS = {".udf"}

    def can_parse(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS

    def parse(self, file_path: Path) -> ParsedDocument:
        self.validate_file(file_path)

        pages = []
        all_text_parts = []
        xml_files = []

        with zipfile.ZipFile(file_path, "r") as zf:
            xml_files = [f for f in zf.namelist() if f.endswith(".xml")]

            for idx, xml_filename in enumerate(sorted(xml_files), start=1):
                with zf.open(xml_filename) as xml_file:
                    text = self._extract_text_from_xml(xml_file.read())

                pages.append(
                    {
                        "page": idx,
                        "text": text,
                        "source_file": xml_filename,
                        "metadata": {"xml_file": xml_filename},
                    }
                )
                all_text_parts.append(text)

        return ParsedDocument(
            file_name=file_path.name,
            total_pages=len(pages),
            raw_text="\n\n".join(all_text_parts),
            pages=pages,
            metadata={"format": "UDF/UYAP", "xml_count": len(xml_files)},
        )

    def _extract_text_from_xml(self, xml_bytes: bytes) -> str:
        """XML'den saf metin çıkarır. Namespace'leri temizler."""
        try:
            root = ET.fromstring(xml_bytes)
            # Tüm metin nodlarını topla
            texts = [
                elem.text.strip()
                for elem in root.iter()
                if elem.text and elem.text.strip()
            ]
            return "\n".join(texts)
        except ET.ParseError:
            # Hatalı XML için ham decode
            return xml_bytes.decode("utf-8", errors="replace")
