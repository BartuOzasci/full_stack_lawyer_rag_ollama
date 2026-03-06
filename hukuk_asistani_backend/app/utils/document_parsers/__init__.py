"""
Belge okuyucu kayıt sistemi (Factory Pattern).
Yeni bir parser eklemek için sadece buraya kayıt yeterli.
"""
from pathlib import Path

from app.core.exceptions import DocumentParseError
from app.utils.document_parsers.base_parser import BaseDocumentParser, ParsedDocument
from app.utils.document_parsers.docx_parser import DocxParser
from app.utils.document_parsers.pdf_parser import PdfParser
from app.utils.document_parsers.udf_parser import UdfParser


class ParserRegistry:
    """Dosya uzantısına göre uygun parser'ı döndüren fabrika."""

    def __init__(self) -> None:
        self._parsers: list[BaseDocumentParser] = [
            PdfParser(),
            DocxParser(),
            UdfParser(),
        ]

    def get_parser(self, file_path: Path) -> BaseDocumentParser:
        """Dosya uzantısına göre uygun parser'ı bul."""
        for parser in self._parsers:
            if parser.can_parse(file_path):
                return parser
        raise DocumentParseError(
            f"Desteklenmeyen dosya formatı: {file_path.suffix}"
        )

    def register(self, parser: BaseDocumentParser) -> None:
        """Yeni bir parser kaydet."""
        self._parsers.append(parser)


__all__ = [
    "ParserRegistry",
    "BaseDocumentParser",
    "ParsedDocument",
    "PdfParser",
    "DocxParser",
    "UdfParser",
]
