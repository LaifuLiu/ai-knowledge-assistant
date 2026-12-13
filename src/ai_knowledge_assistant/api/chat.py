from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from ai_knowledge_assistant.schemas.chat import (
    ChatRequest,
    ChatResponse,
)
from ai_knowledge_assistant.services.llm_service import llm_service

router = APIRouter(prefix="/api/v1/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        content = await llm_service.chat(request.message)

        return ChatResponse(
            content=content,
            model="configured-model",
        )

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail="LLM provider request failed",
        ) from exc

@router.post("/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        llm_service.stream_chat(request.message),
        media_type="text/plain",
    )
