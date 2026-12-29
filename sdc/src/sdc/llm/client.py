"""LLM client abstraction: a mock for tests/CI and a Bedrock Converse client."""

import json
from dataclasses import dataclass
from typing import Protocol

from sdc.config import Settings, get_settings


@dataclass
class LLMResponse:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0


class LLMClient(Protocol):
    def complete(self, system: str, prompt: str) -> LLMResponse: ...


class MockLLMClient:
    """Deterministic client. Returns canned text so tests never call AWS."""

    def __init__(self, canned: list[str] | None = None) -> None:
        self._canned = list(canned or [])
        self.calls: list[tuple[str, str]] = []

    def complete(self, system: str, prompt: str) -> LLMResponse:
        self.calls.append((system, prompt))
        text = self._canned.pop(0) if self._canned else _keyword_triage(prompt)
        return LLMResponse(text=text, input_tokens=len(prompt) // 4, output_tokens=len(text) // 4)


def _keyword_triage(prompt: str) -> str:
    p = prompt.lower()
    if "ssi" in p or "account" in p or "custodian" in p:
        bt = "ssi_mismatch"
    elif "allocation" in p:
        bt = "missing_or_wrong_allocation"
    elif "price" in p or "quantity" in p:
        bt = "price_or_quantity_mismatch"
    else:
        bt = "unknown"
    return json.dumps(
        {
            "break_type": bt,
            "severity": "medium",
            "missing_fields": [],
            "next_step": "Check reference data and follow the SOP",
            "confidence": 0.6,
        }
    )


class BedrockConverseClient:
    """Thin wrapper over the Bedrock Converse API (increment 1.0 / 2.1)."""

    def __init__(self, settings: Settings | None = None) -> None:
        import boto3  # imported lazily so tests don't need AWS config

        self.settings = settings or get_settings()
        self._client = boto3.client("bedrock-runtime", region_name=self.settings.aws_region)

    def complete(self, system: str, prompt: str) -> LLMResponse:
        resp = self._client.converse(
            modelId=self.settings.bedrock_model_id,
            system=[{"text": system}],
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 1024, "temperature": 0.0},
        )
        usage = resp.get("usage", {})
        return LLMResponse(
            text=resp["output"]["message"]["content"][0]["text"],
            input_tokens=usage.get("inputTokens", 0),
            output_tokens=usage.get("outputTokens", 0),
        )


def get_llm_client(settings: Settings | None = None) -> LLMClient:
    settings = settings or get_settings()
    return MockLLMClient() if settings.use_mock_llm else BedrockConverseClient(settings)
