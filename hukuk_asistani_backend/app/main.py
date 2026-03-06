"""
FastAPI uygulama fabrikası.
create_app pattern ile test ve üretim ortamlarında farklı
konfigürasyonlarla uygulama oluşturulabilir.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.core.config import settings
from app.core.exceptions import AppBaseError
from app.core.logging_config import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Uygulama yaşam döngüsü — başlangıç ve kapanış işlemleri."""
    logger.info(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION} başlatılıyor...")
    logger.info(f"   LLM Model: {settings.LLM_MODEL}")
    logger.info(f"   Embedding: {settings.EMBEDDING_MODEL}")
    logger.info(f"   ChromaDB: {settings.CHROMA_PERSIST_DIR}")

    # Gerekli dizinleri oluştur
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    settings.SESSION_DIR.mkdir(parents=True, exist_ok=True)
    settings.CHROMA_PERSIST_DIR.mkdir(parents=True, exist_ok=True)

    yield

    logger.info(f"👋 {settings.APP_NAME} kapatılıyor...")


def create_app() -> FastAPI:
    """FastAPI uygulamasını oluştur ve yapılandır."""
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="Hukuki belgeler üzerinde yapay zeka destekli soru-cevap sistemi",
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
        lifespan=lifespan,
    )

    # ── CORS Middleware ──────────────────────────────────────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ── Global Exception Handler ─────────────────────────────────────────────
    @app.exception_handler(AppBaseError)
    async def app_error_handler(request: Request, exc: AppBaseError):
        """Tüm uygulama hatalarını standart formatta döndür."""
        logger.warning(f"AppError [{exc.status_code}]: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": exc.detail,
                "data": None,
            },
        )

    @app.exception_handler(Exception)
    async def general_error_handler(request: Request, exc: Exception):
        """Beklenmeyen hataları yakala."""
        logger.error(f"Unhandled error: {exc}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "Sunucuda beklenmeyen bir hata oluştu.",
                "data": None,
            },
        )

    # ── Router'ları ekle ─────────────────────────────────────────────────────
    app.include_router(api_router)

    return app


# Uygulama instance'ı
app = create_app()
