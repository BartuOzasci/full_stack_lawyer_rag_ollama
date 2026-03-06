"""
Belge yükleme, listeleme ve silme endpoint'leri.
"""
import shutil
from datetime import datetime
from pathlib import Path

import aiofiles
from fastapi import APIRouter, Depends, File, UploadFile

from app.core.config import settings
from app.core.dependencies import get_rag_pipeline, get_vectorstore_service
from app.core.exceptions import DocumentParseError
from app.core.logging_config import logger
from app.models.api_response import ApiResponse
from app.models.document import (
    DocumentDeleteResponse,
    DocumentInfo,
    DocumentUploadResponse,
)
from app.services.rag_pipeline import RagPipeline
from app.services.vectorstore_service import VectorStoreService
from app.utils.file_validator import validate_file_extension, validate_file_size

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload", response_model=ApiResponse[DocumentUploadResponse])
async def upload_document(
    file: UploadFile = File(...),
    pipeline: RagPipeline = Depends(get_rag_pipeline),
) -> ApiResponse[DocumentUploadResponse]:
    """
    Belge yükle ve vektörleştir.
    Desteklenen formatlar: PDF, DOCX, UDF
    """
    # Doğrulama
    validate_file_extension(file.filename or "")
    file_content = await file.read()
    validate_file_size(len(file_content))

    # Dosyayı diske kaydet
    upload_dir = settings.UPLOAD_DIR
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / (file.filename or "unknown")

    async with aiofiles.open(file_path, "wb") as f:
        await f.write(file_content)

    try:
        # RAG pipeline ile işle
        result = await pipeline.ingest_document(file_path)

        response_data = DocumentUploadResponse(
            doc_id=result["doc_id"],
            file_name=result["file_name"],
            chunk_count=result["chunk_count"],
            total_pages=result["pages"],
            file_size_bytes=len(file_content),
            created_at=datetime.utcnow(),
        )

        logger.info(f"Belge yüklendi: {file.filename} → {result['chunk_count']} chunk")
        return ApiResponse(success=True, data=response_data)

    except Exception as e:
        # Hatalı dosyayı temizle
        if file_path.exists():
            file_path.unlink()
        logger.error(f"Belge yükleme hatası: {e}")
        raise DocumentParseError(f"Belge işlenemedi: {e}") from e


@router.get("", response_model=ApiResponse[list[DocumentInfo]])
async def list_documents(
    vectorstore_svc: VectorStoreService = Depends(get_vectorstore_service),
) -> ApiResponse[list[DocumentInfo]]:
    """Yüklü tüm belgeleri listele."""
    docs = await vectorstore_svc.list_documents()

    doc_list = []
    for doc in docs:
        source = doc.get("source", "Bilinmeyen")
        ext = Path(source).suffix.lower().lstrip(".") if source else "unknown"
        doc_list.append(
            DocumentInfo(
                doc_id=doc["doc_id"],
                file_name=source,
                file_type=ext,
                chunk_count=doc.get("chunk_count", 0),
                total_pages=doc.get("total_pages", 0),
                file_size_bytes=0,  # ChromaDB'de saklanmıyor
                created_at=datetime.utcnow(),  # TODO: metadata'dan al
            )
        )

    return ApiResponse(success=True, data=doc_list)


@router.delete("/{doc_id}", response_model=ApiResponse[DocumentDeleteResponse])
async def delete_document(
    doc_id: str,
    vectorstore_svc: VectorStoreService = Depends(get_vectorstore_service),
) -> ApiResponse[DocumentDeleteResponse]:
    """Belgeyi ChromaDB'den ve diskten sil."""
    # ChromaDB'den sil
    deleted_count = await vectorstore_svc.delete_document(doc_id)

    # Uploads klasöründen temizlik (isteğe bağlı)
    logger.info(f"Belge silindi: {doc_id} ({deleted_count} chunk)")

    return ApiResponse(
        success=True,
        data=DocumentDeleteResponse(
            doc_id=doc_id,
            file_name=f"doc_{doc_id}",
            deleted=True,
        ),
    )


@router.delete("/clear-all", response_model=ApiResponse[dict])
async def clear_all_documents(
    vectorstore_svc: VectorStoreService = Depends(get_vectorstore_service),
) -> ApiResponse[dict]:
    """Tüm belgeleri ChromaDB'den ve uploads klasöründen sil."""
    # ChromaDB'yi temizle
    deleted_chunks = await vectorstore_svc.clear_all()

    # Uploads klasörünü temizle
    upload_dir = settings.UPLOAD_DIR
    deleted_files = 0
    if upload_dir.exists():
        for file_path in upload_dir.iterdir():
            if file_path.is_file():
                try:
                    file_path.unlink()
                    deleted_files += 1
                except Exception as e:
                    logger.warning(f"Dosya silinemedi: {file_path} — {e}")

    logger.info(f"Tüm belgeler temizlendi: {deleted_chunks} chunk, {deleted_files} dosya")
    return ApiResponse(
        success=True,
        data={"deleted_chunks": deleted_chunks, "deleted_files": deleted_files},
    )
