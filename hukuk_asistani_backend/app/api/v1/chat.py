"""
Sohbet ve SSE streaming endpoint'leri.
"""
import json
import time
from datetime import datetime

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.core.dependencies import get_rag_pipeline, get_session_service
from app.core.logging_config import logger
from app.models.api_response import ApiResponse
from app.models.chat import ChatMessage, ChatRequest, ChatResponse
from app.models.session import ConversationHistory, Session, SessionListItem
from app.services.rag_pipeline import RagPipeline
from app.services.session_service import SessionService

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/stream")
async def chat_stream(
    request: ChatRequest,
    pipeline: RagPipeline = Depends(get_rag_pipeline),
    session_svc: SessionService = Depends(get_session_service),
) -> StreamingResponse:
    """
    SSE streaming sohbet endpoint'i.
    Her token Server-Sent Event olarak gönderilir.
    """
    # Session yönetimi
    session_id = request.session_id
    if not session_id:
        session = session_svc.create_session(
            document_name=request.document_name, title="Yeni Sohbet"
        )
        session_id = session.session_id

    # Kullanıcı mesajını kaydet
    user_msg = ChatMessage(
        role="user", content=request.question, timestamp=datetime.utcnow()
    )
    session_svc.add_message(session_id, user_msg)

    # Sohbet geçmişini prompt'a ekle
    request.chat_history = session_svc.format_history_for_prompt(session_id)

    async def event_stream():
        """SSE formatında token stream."""
        full_response = ""
        try:
            # Session ID'yi ilk event olarak gönder
            yield f"data: {json.dumps({'type': 'session', 'session_id': session_id})}\n\n"

            async for token in pipeline.stream_answer(request, session_id):
                # __SOURCES__ özel event'i kontrol et
                if "__SOURCES__" in token:
                    parts = token.split("__SOURCES__")
                    if parts[0]:
                        full_response += parts[0]
                        yield f"data: {json.dumps({'type': 'token', 'content': parts[0]})}\n\n"
                    if len(parts) > 1 and parts[1]:
                        yield f"data: {json.dumps({'type': 'sources', 'content': parts[1]})}\n\n"
                else:
                    full_response += token
                    yield f"data: {json.dumps({'type': 'token', 'content': token})}\n\n"

            # Asistan yanıtını session'a kaydet
            assistant_msg = ChatMessage(
                role="assistant",
                content=full_response,
                timestamp=datetime.utcnow(),
            )
            session_svc.add_message(session_id, assistant_msg)

            # Stream tamamlandı
            yield f"data: {json.dumps({'type': 'done'})}\n\n"

        except Exception as e:
            logger.error(f"SSE stream hatası: {e}")
            yield f"data: {json.dumps({'type': 'error', 'content': str(e)})}\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@router.post("", response_model=ApiResponse[ChatResponse])
async def chat(
    request: ChatRequest,
    pipeline: RagPipeline = Depends(get_rag_pipeline),
    session_svc: SessionService = Depends(get_session_service),
) -> ApiResponse[ChatResponse]:
    """Normal (non-streaming) sohbet endpoint'i."""
    start_time = time.time()

    # Session yönetimi
    session_id = request.session_id
    if not session_id:
        session = session_svc.create_session(document_name=request.document_name)
        session_id = session.session_id

    # Kullanıcı mesajını kaydet
    user_msg = ChatMessage(role="user", content=request.question)
    session_svc.add_message(session_id, user_msg)

    # Geçmişi ekle
    request.chat_history = session_svc.format_history_for_prompt(session_id)

    # Yanıt üret
    answer, sources = await pipeline.get_answer(request)

    # Asistan mesajını kaydet
    assistant_msg = ChatMessage(role="assistant", content=answer, sources=sources)
    session_svc.add_message(session_id, assistant_msg)

    processing_time = (time.time() - start_time) * 1000

    return ApiResponse(
        success=True,
        data=ChatResponse(
            answer=answer,
            sources=sources,
            session_id=session_id,
            processing_time_ms=round(processing_time, 2),
        ),
    )


@router.get(
    "/{session_id}/history", response_model=ApiResponse[ConversationHistory]
)
async def get_chat_history(
    session_id: str,
    session_svc: SessionService = Depends(get_session_service),
) -> ApiResponse[ConversationHistory]:
    """Belirli bir session'ın sohbet geçmişini getir."""
    history = session_svc.get_history(session_id)
    return ApiResponse(success=True, data=history)


@router.get("/sessions", response_model=ApiResponse[list[SessionListItem]])
async def list_sessions(
    session_svc: SessionService = Depends(get_session_service),
) -> ApiResponse[list[SessionListItem]]:
    """Tüm sohbet oturumlarını listele."""
    sessions = session_svc.list_sessions()
    return ApiResponse(success=True, data=sessions)


@router.delete("/{session_id}", response_model=ApiResponse[dict])
async def delete_session(
    session_id: str,
    session_svc: SessionService = Depends(get_session_service),
) -> ApiResponse[dict]:
    """Sohbet oturumunu sil."""
    session_svc.delete_session(session_id)
    return ApiResponse(success=True, data={"session_id": session_id, "deleted": True})


@router.delete("/sessions/clear-all", response_model=ApiResponse[dict])
async def clear_all_sessions(
    session_svc: SessionService = Depends(get_session_service),
) -> ApiResponse[dict]:
    """Tüm sohbet oturumlarını sil."""
    deleted_count = session_svc.clear_all_sessions()
    return ApiResponse(
        success=True,
        data={"deleted_count": deleted_count},
    )
