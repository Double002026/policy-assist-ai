from collections import deque

from fastapi.testclient import TestClient
from openai import OpenAIError

from app.main import app


def test_ai_provider_failure(monkeypatch):

    def fake_answer(question):
        raise OpenAIError("Simulated AI failure")

    monkeypatch.setattr(
        "app.main.answer_question",
        fake_answer
    )

    monkeypatch.setattr(
        "app.auth.APP_API_KEY",
        "test-only-key"
    )

    monkeypatch.setattr(
        "app.rate_limit.request_times",
        deque()
    )

    client = TestClient(app)

    response = client.post(
        "/ask",
        json={"question": "What is my deductible?"},
        headers={"X-API-Key": "test-only-key"}
    )

    assert response.status_code == 502

    assert response.json() == {
        "detail": "AI service request failed."
    }