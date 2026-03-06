"""
Pytest fixtures — tüm testlerin kullandığı ortak kurulumlar.
"""
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    """FastAPI test client'ı."""
    return TestClient(app)


@pytest.fixture
def sample_pdf(tmp_path: Path) -> Path:
    """Basit bir test PDF dosyası oluşturur."""
    # PyMuPDF ile minimal PDF oluştur
    try:
        import fitz
        doc = fitz.open()
        page = doc.new_page()
        page.insert_text((72, 72), "Bu bir test belgesidir.\nHukuki içerik örneği.")
        pdf_path = tmp_path / "test_document.pdf"
        doc.save(str(pdf_path))
        doc.close()
        return pdf_path
    except ImportError:
        pytest.skip("PyMuPDF (fitz) yüklü değil.")


@pytest.fixture
def sample_text() -> str:
    """Örnek hukuki metin."""
    return """
    MADDE 1 – Bu kanunun amacı, hukuki süreçlerin 
    dijital ortamda yönetilmesini düzenlemektir.

    MADDE 2 – Kanun kapsamında tüm gerçek ve tüzel 
    kişiler bu düzenlemeye tabidir.

    MADDE 3 – Taraflar arasındaki uyuşmazlıklar, 
    yetkili mahkemeler tarafından çözüme kavuşturulur.
    """
