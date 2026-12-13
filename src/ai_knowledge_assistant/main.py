from fastapi import FastAPI

from ai_knowledge_assistant.api.chat import router as chat_router

app = FastAPI(
    title="AI Knowledge Assistant",
    version="0.1.0",
)

app.include_router(chat_router)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
