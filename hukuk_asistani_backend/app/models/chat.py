"""
Sohbet ile ilgili Pydantic şemaları.
SSE streaming ve normal yanıt modelleri.
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """Tekil sohbet mesajı."""

    role: str  # "user" | "assistant"
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    sources: list["SourceReference"] = Field(default_factory=list)


class SourceReference(BaseModel):
    """Kaynak referansı — hangi belgeden alındı."""

    file_name: str
    page: int = 0
    relevance_score: float = 0.0
    snippet: str = ""


class ChatRequest(BaseModel):
    """Kullanıcıdan gelen sohbet isteği."""

    question: str
    session_id: Optional[str] = None
    document_name: Optional[str] = None  # Belirli bir belgeye soru sorulacaksa
    chat_history: Optional[str] = None


class ChatResponse(BaseModel):
    """Normal (non-streaming) sohbet yanıtı."""

    answer: str
    sources: list[SourceReference] = Field(default_factory=list)
    session_id: str
    processing_time_ms: float = 0.0


# Forward ref güncelleme
ChatMessage.model_rebuild()
