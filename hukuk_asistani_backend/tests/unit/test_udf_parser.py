"""
UDF parser birim testleri.
"""
import zipfile
import pytest
from pathlib import Path

from app.utils.document_parsers.udf_parser import UdfParser


class TestUdfParser:
    def setup_method(self):
        self.parser = UdfParser()

    def test_can_parse_udf(self):
        assert self.parser.can_parse(Path("test.udf")) is True
        assert self.parser.can_parse(Path("test.UDF")) is True

    def test_cannot_parse_other(self):
        assert self.parser.can_parse(Path("test.pdf")) is False
        assert self.parser.can_parse(Path("test.docx")) is False

    def test_parse_valid_udf(self, tmp_path: Path):
        """Minimal UDF (ZIP+XML) dosyası oluştur ve test et."""
        udf_path = tmp_path / "test.udf"

        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
        <document>
            <title>Test Dava Dosyası</title>
            <content>Bu bir test içeriğidir.</content>
        </document>
        """

        with zipfile.ZipFile(udf_path, "w") as zf:
            zf.writestr("doc1.xml", xml_content)
            zf.writestr("doc2.xml", xml_content)

        result = self.parser.parse(udf_path)
        assert result.file_name == "test.udf"
        assert result.total_pages == 2
        assert "Test Dava Dosyası" in result.raw_text
        assert result.metadata["format"] == "UDF/UYAP"

    def test_parse_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            self.parser.parse(Path("nonexistent.udf"))
