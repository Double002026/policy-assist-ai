
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(
    app,
    headers={"X-API-Key": "test-only-key"}
)

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_invalid_question():
    response = client.post(
        "/ask",
        json={"question": "Hi"}
    )

    assert response.status_code == 422


def test_missing_question():
    response = client.post(
        "/ask",
        json={}
    )

    assert response.status_code == 422


def test_monitoring_header():
    response = client.get("/health")

    assert "x-process-time" in response.headers



def test_ask_with_mock(monkeypatch):

    def fake_answer(question):
        return {
            "question": question,
            "answer": "The deductible is $500.",
            "retrieved_sources": []
        }

    monkeypatch.setattr(
        "app.main.answer_question",
        fake_answer
    )

    response = client.post(
        "/ask",
        json={
            "question": "What is my auto deductible?"
        }
    )

    assert response.status_code == 200
    assert response.json()["answer"] == (
        "The deductible is $500."
    )
