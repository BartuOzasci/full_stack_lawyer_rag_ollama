"""
PDF parser birim testleri.
"""
import pytest
from pathlib import Path

from app.utils.document_parsers.pdf_parser import PdfParser


class TestPdfParser:
    def setup_method(self):
        self.parser = PdfParser()

    def test_can_parse_pdf(self):
        assert self.parser.can_parse(Path("test.pdf")) is True
        assert self.parser.can_parse(Path("test.PDF")) is True

    def test_cannot_parse_other(self):
        assert self.parser.can_parse(Path("test.docx")) is False
        assert self.parser.can_parse(Path("test.txt")) is False

    def test_parse_valid_pdf(self, sample_pdf: Path):
        result = self.parser.parse(sample_pdf)
        assert result.file_name == "test_document.pdf"
        assert result.total_pages >= 1
        assert len(result.raw_text) > 0
        assert result.metadata["format"] == "PDF"

    def test_parse_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            self.parser.parse(Path("nonexistent.pdf"))
