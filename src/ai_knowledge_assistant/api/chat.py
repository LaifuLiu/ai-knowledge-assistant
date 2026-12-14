from fastapi import APIRouter, HTTPException
from fastapi.sse import EventSourceResponse, ServerSentEvent

import json
from collections.abc import AsyncIterator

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

@router.post("/stream", response_class=EventSourceResponse)
async def chat_stream(request: ChatRequest) -> AsyncIterator[ServerSentEvent]:
    async for content in llm_service.stream_chat(request.message):
        yield ServerSentEvent(event="message", data={"content": content})

    yield ServerSentEvent(event="done", data={"status": "completed"})