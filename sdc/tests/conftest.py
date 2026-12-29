import pytest
from fastapi.testclient import TestClient

from sdc.api.app import app, llm_dep
from sdc.llm.client import MockLLMClient


@pytest.fixture(autouse=True)
def _mock_llm_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests must never call AWS."""
    monkeypatch.setenv("SDC_USE_MOCK_LLM", "true")


@pytest.fixture
def mock_llm() -> MockLLMClient:
    return MockLLMClient()


@pytest.fixture
def client(mock_llm: MockLLMClient):
    app.dependency_overrides[llm_dep] = lambda: mock_llm
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
