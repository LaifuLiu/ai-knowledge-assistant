from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Assistant",
    description="An AI-powered knowledge assistant with RAG and Agent capabilities.",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "ai-knowledge-assistant",
    }
