"""Domain models shared by the API, agent and tools."""

from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    SSI_MISMATCH = "ssi_mismatch"
    ALLOCATION = "missing_or_wrong_allocation"
    PRICE_QUANTITY = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Trade(BaseModel):
    trade_id: str
    isin: str
    side: str
    quantity: float
    price: float
    counterparty_id: str
    settlement_date: str


class SSI(BaseModel):
    counterparty_id: str
    custodian: str
    account_number: str  # classified confidential - never log in clear text
    bic: str


class Break(BaseModel):
    break_id: str
    trade_id: str
    description: str
    counterparty_email: str | None = None


class TriageResult(BaseModel):
    """Structured output of the triage call (increment 2.1)."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)


class Citation(BaseModel):
    document: str
    section: str
    snippet: str


class Decision(StrEnum):
    APPROVE = "approve"
    EDIT = "edit"
    REJECT = "reject"


class ApprovalRequest(BaseModel):
    decision: Decision
    edited_message: str | None = None
    reviewer: str
