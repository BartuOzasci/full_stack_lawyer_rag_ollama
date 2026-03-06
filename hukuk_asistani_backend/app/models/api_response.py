"""
Tüm API endpoint'leri bu standart formatı kullanır.
Frontend her yanıtta aynı yapıyı bekler — tip güvenliği artar.
"""
from datetime import datetime
from typing import Generic, Optional, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """Standart API yanıt zarfı."""

    success: bool
    data: Optional[T] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class PaginatedResponse(BaseModel, Generic[T]):
    """Sayfalanmış yanıt zarfı."""

    items: list[T]
    total: int
    page: int
    page_size: int
    has_next: bool
