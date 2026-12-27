from collections import deque

import pytest


@pytest.fixture(autouse=True)
def configure_test_environment(monkeypatch):

    monkeypatch.setattr(
        "app.auth.APP_API_KEY",
        "test-only-key"
    )

    monkeypatch.setattr(
        "app.rate_limit.request_times",
        deque()
    )