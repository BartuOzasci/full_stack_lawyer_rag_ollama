"""
Ortak servis interface'i.
Tüm servislerin uyması gereken temel yapı.
"""
from abc import ABC, abstractmethod

from app.core.logging_config import logger


class BaseService(ABC):
    """Tüm servislerin temel sınıfı."""

    def __init__(self) -> None:
        self.logger = logger.bind(service=self.__class__.__name__)

    @abstractmethod
    async def health_check(self) -> bool:
        """Servisin sağlık durumunu kontrol eder."""
        ...
