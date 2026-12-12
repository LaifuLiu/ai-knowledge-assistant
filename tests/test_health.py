from fastapi.testclient import TestClient

from ai_knowledge_assistant.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "ai-knowledge-assistant",
    }
