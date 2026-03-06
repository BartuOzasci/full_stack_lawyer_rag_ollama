"""
Chat endpoint entegrasyon testleri.
"""
import pytest


class TestChatEndpoint:
    """Chat API endpoint testleri."""

    def test_ping(self, client):
        """Health ping kontrolü."""
        response = client.get("/api/v1/health/ping")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"

    def test_list_sessions_empty(self, client):
        """Boş session listesi."""
        response = client.get("/api/v1/chat/sessions")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_list_documents_empty(self, client):
        """Boş belge listesi."""
        response = client.get("/api/v1/documents")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
