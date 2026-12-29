"""Typed agent state carried between nodes (increment 2.6)."""

from enum import StrEnum

from pydantic import BaseModel, Field

from sdc.models import Break, Citation, TriageResult


class Status(StrEnum):
    RUNNING = "running"
    AWAITING_APPROVAL = "awaiting_approval"
    ESCALATED = "escalated"
    DONE = "done"
    REJECTED = "rejected"
    FAILED = "failed"


class AgentState(BaseModel):
    brk: Break
    status: Status = Status.RUNNING
    triage: TriageResult | None = None
    trade: dict | None = None
    ssi: dict | None = None
    citations: list[Citation] = Field(default_factory=list)
    proposed_message: str | None = None
    final_message: str | None = None
    approved_by: str | None = None
    steps: int = 0
    trace: list[str] = Field(default_factory=list)
    error: str | None = None
