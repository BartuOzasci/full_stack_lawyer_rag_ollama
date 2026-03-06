"""
LLM servisi — Ollama/Qwen2.5 iletişimi.
Streaming ve normal yanıt modlarını destekler.
"""
from typing import AsyncIterator

import httpx

from app.core.config import settings
from app.core.exceptions import LlmConnectionError
from app.core.logging_config import logger
from app.services.base_service import BaseService


class LlmService(BaseService):
    """Ollama LLM servisi — streaming ve normal yanıt."""

    def __init__(self) -> None:
        super().__init__()
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.LLM_MODEL
        self.temperature = settings.LLM_TEMPERATURE

    async def generate(self, prompt: str) -> str:
        """Normal (non-streaming) yanıt üretir."""
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                            "temperature": self.temperature,
                            "num_ctx": settings.LLM_CONTEXT_WINDOW,
                        },
                    },
                )
                response.raise_for_status()
                data = response.json()
                return data.get("response", "")
        except httpx.ConnectError as e:
            logger.error(f"Ollama bağlantı hatası: {e}")
            raise LlmConnectionError(
                "Ollama servisine bağlanılamadı. Lütfen Ollama'nın çalıştığından emin olun."
            ) from e
        except Exception as e:
            logger.error(f"LLM hatası: {e}")
            raise LlmConnectionError(f"LLM yanıt üretemedi: {e}") from e

    async def stream(self, messages: list) -> AsyncIterator[str]:
        """
        Streaming yanıt üretir — her token geldiğinde yield eder.
        LangChain message formatını Ollama formatına dönüştürür.
        """
        # LangChain messages → Ollama format dönüşümü
        ollama_messages = []
        for msg in messages:
            if hasattr(msg, "content"):
                role = "system" if msg.type == "system" else "user"
                ollama_messages.append({"role": role, "content": msg.content})
            elif isinstance(msg, dict):
                ollama_messages.append(msg)

        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                async with client.stream(
                    "POST",
                    f"{self.base_url}/api/chat",
                    json={
                        "model": self.model,
                        "messages": ollama_messages,
                        "stream": True,
                        "options": {
                            "temperature": self.temperature,
                            "num_ctx": settings.LLM_CONTEXT_WINDOW,
                        },
                    },
                ) as response:
                    response.raise_for_status()
                    async for line in response.aiter_lines():
                        if not line:
                            continue
                        import json

                        try:
                            data = json.loads(line)
                            token = data.get("message", {}).get("content", "")
                            if token:
                                yield token
                            if data.get("done", False):
                                break
                        except json.JSONDecodeError:
                            continue
        except httpx.ConnectError as e:
            logger.error(f"Ollama streaming bağlantı hatası: {e}")
            raise LlmConnectionError(
                "Ollama servisine bağlanılamadı. Lütfen Ollama'nın çalıştığından emin olun."
            ) from e

    async def health_check(self) -> bool:
        """Ollama servisi çalışıyor mu?"""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                return response.status_code == 200
        except Exception:
            return False
