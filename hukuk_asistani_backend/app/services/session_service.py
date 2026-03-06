"""
Sohbet geçmişi ve session yönetimi.
JSON dosyaları ile kalıcılık sağlanır.
"""
import json
import uuid
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Optional

from app.core.config import settings
from app.core.exceptions import SessionNotFoundError
from app.core.logging_config import logger
from app.models.chat import ChatMessage
from app.models.session import ConversationHistory, Session, SessionListItem
from app.services.base_service import BaseService


class SessionService(BaseService):
    """Sohbet oturumu yönetim servisi."""

    def __init__(self) -> None:
        super().__init__()
        self.session_dir = settings.SESSION_DIR
        self.session_dir.mkdir(parents=True, exist_ok=True)
        self.max_history = settings.MAX_HISTORY_LENGTH

    def _session_path(self, session_id: str) -> Path:
        """Session dosya yolunu döndürür."""
        return self.session_dir / f"{session_id}.json"

    def create_session(
        self, document_name: Optional[str] = None, title: str = "Yeni Sohbet"
    ) -> Session:
        """Yeni bir sohbet oturumu oluştur."""
        session = Session(
            session_id=str(uuid.uuid4()),
            title=title,
            document_name=document_name,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        self._save_session(session)
        logger.info(f"Yeni session oluşturuldu: {session.session_id}")
        return session

    def get_session(self, session_id: str) -> Session:
        """Session'ı dosyadan oku."""
        path = self._session_path(session_id)
        if not path.exists():
            raise SessionNotFoundError(f"Session bulunamadı: {session_id}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Session(**data)

    def add_message(self, session_id: str, message: ChatMessage) -> Session:
        """Session'a yeni mesaj ekle."""
        session = self.get_session(session_id)
        session.messages.append(message)

        # Max mesaj sayısını aş — eski mesajları kaldır
        if len(session.messages) > self.max_history:
            session.messages = session.messages[-self.max_history :]

        session.updated_at = datetime.utcnow()

        # İlk kullanıcı mesajını başlık olarak kullan
        if session.title == "Yeni Sohbet" and message.role == "user":
            session.title = message.content[:60] + (
                "..." if len(message.content) > 60 else ""
            )

        self._save_session(session)
        return session

    def get_history(self, session_id: str) -> ConversationHistory:
        """Session'ın mesaj geçmişini döndür."""
        session = self.get_session(session_id)
        return ConversationHistory(
            session_id=session.session_id,
            messages=session.messages,
            total_messages=len(session.messages),
        )

    def format_history_for_prompt(self, session_id: str) -> str:
        """Session geçmişini LLM prompt formatında döndür."""
        try:
            session = self.get_session(session_id)
        except SessionNotFoundError:
            return ""

        parts = []
        for msg in session.messages[-10:]:  # Son 10 mesajı kullan
            role_label = "Kullanıcı" if msg.role == "user" else "Asistan"
            parts.append(f"{role_label}: {msg.content}")
        return "\n".join(parts)

    def list_sessions(self) -> list[SessionListItem]:
        """Tüm session'ları listele (en yeni önce)."""
        sessions = []
        for file_path in self.session_dir.glob("*.json"):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                session = Session(**data)
                sessions.append(
                    SessionListItem(
                        session_id=session.session_id,
                        title=session.title,
                        message_count=len(session.messages),
                        document_name=session.document_name,
                        created_at=session.created_at,
                        updated_at=session.updated_at,
                    )
                )
            except Exception as e:
                logger.warning(f"Session dosyası okunamadı: {file_path} — {e}")

        # En yeni önce
        sessions.sort(key=lambda s: s.updated_at, reverse=True)
        return sessions

    def delete_session(self, session_id: str) -> bool:
        """Session'ı sil."""
        path = self._session_path(session_id)
        if not path.exists():
            raise SessionNotFoundError(f"Session bulunamadı: {session_id}")
        path.unlink()
        logger.info(f"Session silindi: {session_id}")
        return True

    def clear_all_sessions(self) -> int:
        """Tüm session'ları sil. Silinen session sayısını döndürür."""
        count = 0
        for file_path in self.session_dir.glob("*.json"):
            try:
                file_path.unlink()
                count += 1
            except Exception as e:
                logger.warning(f"Session dosyası silinemedi: {file_path} — {e}")
        logger.info(f"Tüm session'lar temizlendi: {count} adet silindi")
        return count

    def _save_session(self, session: Session) -> None:
        """Session'ı JSON dosyasına yaz."""
        path = self._session_path(session.session_id)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(session.model_dump(mode="json"), f, ensure_ascii=False, indent=2, default=str)

    async def health_check(self) -> bool:
        """Session dizini erişilebilir mi?"""
        return self.session_dir.exists() and self.session_dir.is_dir()
