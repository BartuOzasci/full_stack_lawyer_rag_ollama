"""
Sistem durum kontrolü endpoint'i.
Tüm servislerin sağlık durumunu raporlar.
"""
from fastapi import APIRouter, Depends

from app.core.dependencies import (
    get_embedding_service,
    get_llm_service,
    get_vectorstore_service,
)
from app.models.api_response import ApiResponse
from app.services.embedding_service import EmbeddingService
from app.services.llm_service import LlmService
from app.services.vectorstore_service import VectorStoreService

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", response_model=ApiResponse[dict])
async def health_check(
    embedding_svc: EmbeddingService = Depends(get_embedding_service),
    vectorstore_svc: VectorStoreService = Depends(get_vectorstore_service),
    llm_svc: LlmService = Depends(get_llm_service),
) -> ApiResponse[dict]:
    """Tüm servislerin sağlık durumunu kontrol et."""
    status = {
        "embedding": await embedding_svc.health_check(),
        "vectorstore": await vectorstore_svc.health_check(),
        "llm": await llm_svc.health_check(),
    }

    all_healthy = all(status.values())
    stats = await vectorstore_svc.get_collection_stats()

    return ApiResponse(
        success=all_healthy,
        data={
            "services": status,
            "vectorstore_stats": stats,
            "status": "healthy" if all_healthy else "degraded",
        },
    )


@router.get("/ping")
async def ping():
    """Basit yaşam kontrolü."""
    return {"status": "ok"}
