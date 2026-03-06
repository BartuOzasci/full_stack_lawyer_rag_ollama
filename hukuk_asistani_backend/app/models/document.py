"""
Belge ile ilgili Pydantic şemaları.
Frontend ile aynı veri kontratını paylaşır.
"""
from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class DocumentChunk(BaseModel):
    """Tek bir belge parçası (chunk)."""

    chunk_id: str
    document_id: str
    content: str
    page: int = 0
    metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentUploadResponse(BaseModel):
    """Dosya yükleme yanıt modeli."""

    doc_id: str
    file_name: str
    chunk_count: int
    total_pages: int
    file_size_bytes: int
    created_at: datetime = Field(default_factory=datetime.utcnow)


class DocumentInfo(BaseModel):
    """Belge listesi için özet bilgi."""

    doc_id: str
    file_name: str
    file_type: str  # pdf, docx, udf
    chunk_count: int
    total_pages: int
    file_size_bytes: int
    created_at: datetime
    summary: Optional[str] = None


class DocumentDeleteResponse(BaseModel):
    """Belge silme yanıt modeli."""

    doc_id: str
    file_name: str
    deleted: bool = True
