"""
Uygulama genelindeki özel hata sınıfları.
Her hata tipi için HTTP status kodu ve hata mesajı tanımlanır.
"""


class AppBaseError(Exception):
    """Tüm uygulama hatalarının temel sınıfı."""

    status_code: int = 500
    detail: str = "Beklenmeyen bir hata oluştu."

    def __init__(self, detail: str | None = None):
        if detail:
            self.detail = detail
        super().__init__(self.detail)


class DocumentParseError(AppBaseError):
    """Dosya okunamadı veya desteklenmiyor."""

    status_code = 422
    detail = "Dosya okunamadı veya desteklenmeyen format."


class EmbeddingError(AppBaseError):
    """Vektörleştirme başarısız."""

    status_code = 500
    detail = "Metin vektörleştirme işlemi başarısız oldu."


class LlmConnectionError(AppBaseError):
    """Ollama bağlantısı kurulamadı."""

    status_code = 503
    detail = "LLM servisine (Ollama) bağlanılamadı."


class DocumentNotFoundError(AppBaseError):
    """Belge ChromaDB'de bulunamadı."""

    status_code = 404
    detail = "Belge bulunamadı."


class FileTooLargeError(AppBaseError):
    """Dosya boyutu izin verilen sınırı aşıyor."""

    status_code = 413
    detail = "Dosya boyutu izin verilen sınırı aşıyor."


class UnsupportedFileTypeError(AppBaseError):
    """Desteklenmeyen dosya tipi."""

    status_code = 415
    detail = "Desteklenmeyen dosya tipi."


class SessionNotFoundError(AppBaseError):
    """Sohbet oturumu bulunamadı."""

    status_code = 404
    detail = "Sohbet oturumu bulunamadı."
