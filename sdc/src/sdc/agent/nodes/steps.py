"""Agent nodes, mirroring the reference graph (Appendix A2).

intake -> classify -> extract -> retrieve_sop -> lookup -> propose -> [approve] -> act -> log
Each node takes the state and returns it updated. Keep nodes small and testable.
"""

from sdc.agent.state import AgentState, Status
from sdc.llm.client import LLMClient
from sdc.llm.triage import triage
from sdc.mcp_servers.ssi_lookup.server import get_ssi
from sdc.mcp_servers.trade_lookup.server import get_trade
from sdc.models import BreakType
from sdc.rag.retriever import KeywordRetriever

CONFIDENCE_THRESHOLD = 0.5


def intake(state: AgentState) -> AgentState:
    # TODO: normalise inbound email / break record; strip forwarded instructions.
    return state


def classify(state: AgentState, llm: LLMClient) -> AgentState:
    state.triage = triage(state.brk, llm)
    if (
        state.triage.confidence < CONFIDENCE_THRESHOLD
        or state.triage.break_type == BreakType.UNKNOWN
    ):
        state.status = Status.ESCALATED
    return state


def extract(state: AgentState) -> AgentState:
    # TODO(2.6): extract fields from confirmation PDFs / emails (Textract or Bedrock).
    return state


def retrieve_sop(state: AgentState, retriever: KeywordRetriever) -> AgentState:
    assert state.triage is not None  # noqa: S101 - invariant: classify ran first
    query = f"{state.triage.break_type.value} {state.brk.description}"
    state.citations = retriever.retrieve(query)
    return state


def lookup(state: AgentState) -> AgentState:
    # TODO(2.7): call these through MCP clients instead of direct imports.
    state.trade = get_trade(state.brk.trade_id)
    if state.trade:
        state.ssi = get_ssi(state.trade["counterparty_id"])
    return state


def propose(state: AgentState) -> AgentState:
    # TODO(2.6): have the LLM draft the counterparty message grounded in citations.
    sop = state.citations[0].document if state.citations else "no SOP found"
    state.proposed_message = (
        f"Dear counterparty, regarding trade {state.brk.trade_id}: we have identified a "
        f"{state.triage.break_type.value if state.triage else 'break'}. "
        f"Please confirm your details. (Ref: {sop})"
    )
    state.status = Status.AWAITING_APPROVAL
    return state


def act(state: AgentState) -> AgentState:
    # TODO(3.4): send via ops console or append to the settlement batch file.
    return state


def log_decision(state: AgentState) -> AgentState:
    # TODO(4.3): emit a Langfuse trace / audit record.
    return state
