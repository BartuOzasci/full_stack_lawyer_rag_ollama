"""
RAG pipeline entegrasyon testleri.
"""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch


class TestRagPipeline:
    """RAG pipeline entegrasyon testleri (mock'lu)."""

    @pytest.mark.asyncio
    async def test_ingest_document_mock(self, sample_pdf):
        """Belge yükleme akışını mock ile test et."""
        from app.services.rag_pipeline import RagPipeline

        mock_embedding = MagicMock()
        mock_vectorstore = MagicMock()
        mock_vectorstore.add_documents = AsyncMock(return_value="test-doc-id")
        mock_llm = MagicMock()

        pipeline = RagPipeline(
            embedding_svc=mock_embedding,
            vectorstore_svc=mock_vectorstore,
            llm_svc=mock_llm,
        )

        result = await pipeline.ingest_document(sample_pdf)
        assert result["doc_id"] == "test-doc-id"
        assert result["chunk_count"] > 0
