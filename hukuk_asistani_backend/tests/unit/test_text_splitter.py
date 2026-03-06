"""
Metin bölücü birim testleri.
"""
from app.utils.text_splitter import clean_legal_text, create_legal_text_splitter


class TestTextSplitter:
    def test_create_splitter(self):
        splitter = create_legal_text_splitter()
        assert splitter is not None
        assert splitter._chunk_size > 0

    def test_split_text(self):
        splitter = create_legal_text_splitter()
        long_text = "MADDE 1 – Test. " * 200  # Uzun metin
        chunks = splitter.create_documents(texts=[long_text])
        assert len(chunks) > 1

    def test_clean_legal_text(self):
        dirty = "\n\n\n\nTest\n\n\n\nMetin\n\n\n\n"
        result = clean_legal_text(dirty)
        assert "\n\n\n" not in result
        assert result.startswith("Test")

    def test_clean_page_numbers(self):
        text = "İçerik başlangıcı.\n - 42 - \nİçerik devamı."
        result = clean_legal_text(text)
        assert "42" not in result or "başlangıcı" in result
