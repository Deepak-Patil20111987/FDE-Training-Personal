"""Agent orchestration with a human-approval pause and a step budget.

This is a minimal plain-Python runner so the skeleton works end to end.
TODO(2.6): replace with a LangGraph StateGraph (`uv add langgraph`) using
`interrupt()` before `act` and a checkpointer keyed by break_id.
"""

from collections.abc import Callable

from sdc.agent.nodes import steps
from sdc.agent.state import AgentState, Status
from sdc.config import get_settings
from sdc.llm.client import LLMClient
from sdc.models import ApprovalRequest, Break, Decision
from sdc.rag.retriever import KeywordRetriever

Node = Callable[[AgentState], AgentState]


def _run(state: AgentState, nodes: list[tuple[str, Node]], max_steps: int) -> AgentState:
    for name, node in nodes:
        if state.status != Status.RUNNING:
            break
        if state.steps >= max_steps:
            state.status = Status.FAILED
            state.error = "step budget exceeded"
            break
        state.steps += 1
        state.trace.append(name)
        try:
            state = node(state)
        except Exception as exc:  # fail closed, never crash the desk
            state.status = Status.FAILED
            state.error = f"{name}: {exc}"
            break
    return state


def start(
    brk: Break,
    llm: LLMClient,
    retriever: KeywordRetriever,
    max_steps: int | None = None,
) -> AgentState:
    """Run from intake up to the approval pause (or escalation/failure)."""
    budget = max_steps or get_settings().max_agent_steps
    nodes: list[tuple[str, Node]] = [
        ("intake", steps.intake),
        ("classify", lambda s: steps.classify(s, llm)),
        ("extract", steps.extract),
        ("retrieve_sop", lambda s: steps.retrieve_sop(s, retriever)),
        ("lookup", steps.lookup),
        ("propose", steps.propose),
    ]
    return _run(AgentState(brk=brk), nodes, budget)


def resume(
    state: AgentState, approval: ApprovalRequest, max_steps: int | None = None
) -> AgentState:
    """Apply the human decision. Nothing is sent or written without approval."""
    if state.status != Status.AWAITING_APPROVAL:
        raise ValueError(f"break {state.brk.break_id} is not awaiting approval")
    state.approved_by = approval.reviewer
    state.trace.append(f"approve:{approval.decision.value}")
    if approval.decision == Decision.REJECT:
        state.status = Status.REJECTED
        return steps.log_decision(state)
    state.final_message = (
        approval.edited_message if approval.decision == Decision.EDIT else state.proposed_message
    )
    budget = max_steps or get_settings().max_agent_steps
    state.status = Status.RUNNING
    state = _run(state, [("act", steps.act), ("log", steps.log_decision)], budget)
    if state.status == Status.RUNNING:
        state.status = Status.DONE
    return state
