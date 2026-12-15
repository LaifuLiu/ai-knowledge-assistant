from openai import AsyncOpenAI

from ai_knowledge_assistant.core.config import settings
from collections.abc import AsyncIterator


class LLMService:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
            timeout=60.0,
        )

    async def chat(self, message: str) -> str:
        response = await self.client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {
                    "role": "user",
                    "content": message,
                }
            ],
        )

        return response.choices[0].message.content or ""

    async def stream_chat(self, messages: str) -> AsyncIterator[str]:
        stream = await self.client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {
                    "role": "user",
                    "content": messages,
                }
            ],
            stream=True,
        )

        try:
            async for chunk in stream:
                if not chunk.choices:
                    continue

                content = chunk.choices[0].delta.content

                if content:
                    yield content
        finally:
            await stream.aclose()

        
llm_service = LLMService()
