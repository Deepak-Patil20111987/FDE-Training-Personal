import pytest

from sdc.agent import graph
from sdc.agent.state import Status
from sdc.data import breaks
from sdc.llm.client import MockLLMClient
from sdc.models import ApprovalRequest, Decision
from sdc.rag.retriever import KeywordRetriever


@pytest.fixture
def retriever():
    return KeywordRetriever()


def test_pauses_for_approval(retriever):
    state = graph.start(breaks()["B-001"], MockLLMClient(), retriever)
    assert state.status == Status.AWAITING_APPROVAL
    assert state.trace == ["intake", "classify", "extract", "retrieve_sop", "lookup", "propose"]
    assert state.citations, "answer must be grounded in an SOP"


def test_approve_runs_act_and_log(retriever):
    state = graph.start(breaks()["B-001"], MockLLMClient(), retriever)
    state = graph.resume(state, ApprovalRequest(decision=Decision.APPROVE, reviewer="a1"))
    assert state.status == Status.DONE
    assert state.trace[-2:] == ["act", "log"]


def test_edit_uses_edited_message(retriever):
    state = graph.start(breaks()["B-001"], MockLLMClient(), retriever)
    req = ApprovalRequest(decision=Decision.EDIT, edited_message="custom", reviewer="a1")
    assert graph.resume(state, req).final_message == "custom"


def test_reject_never_acts(retriever):
    state = graph.start(breaks()["B-001"], MockLLMClient(), retriever)
    state = graph.resume(state, ApprovalRequest(decision=Decision.REJECT, reviewer="a1"))
    assert state.status == Status.REJECTED
    assert "act" not in state.trace


def test_step_budget(retriever):
    state = graph.start(breaks()["B-001"], MockLLMClient(), retriever, max_steps=2)
    assert state.status == Status.FAILED
    assert state.error == "step budget exceeded"


def test_low_confidence_escalates(retriever):
    low = (
        '{"break_type": "ssi_mismatch", "severity": "low", "missing_fields": [], '
        '"next_step": "?", "confidence": 0.1}'
    )
    state = graph.start(breaks()["B-001"], MockLLMClient([low]), retriever)
    assert state.status == Status.ESCALATED
