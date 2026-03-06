"""
Oturum (session) ile ilgili Pydantic şemaları.
Sohbet geçmişi ve session yönetimi.
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.models.chat import ChatMessage


class Session(BaseModel):
    """Tekil sohbet oturumu."""

    session_id: str
    title: str = "Yeni Sohbet"
    messages: list[ChatMessage] = Field(default_factory=list)
    document_name: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class SessionListItem(BaseModel):
    """Session listesi için özet bilgi."""

    session_id: str
    title: str
    message_count: int
    document_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class ConversationHistory(BaseModel):
    """Bir session'ın tüm konuşma geçmişi."""

    session_id: str
    messages: list[ChatMessage] = Field(default_factory=list)
    total_messages: int = 0
