"""FastAPI front door for the ops console. Run: uv run uvicorn sdc.api.app:app --reload"""

from fastapi import Depends, FastAPI, HTTPException

from sdc import __version__, data
from sdc.agent import graph
from sdc.agent.state import AgentState
from sdc.llm.client import LLMClient, get_llm_client
from sdc.models import ApprovalRequest, Break
from sdc.rag.retriever import KeywordRetriever

app = FastAPI(title="Settlement Desk Copilot", version=__version__)

# TODO(3.1): replace with AgentCore Memory / a persistent checkpointer.
_RUNS: dict[str, AgentState] = {}


def llm_dep() -> LLMClient:
    return get_llm_client()


def retriever_dep() -> KeywordRetriever:
    return KeywordRetriever()


def _get_break(break_id: str) -> Break:
    brk = data.breaks().get(break_id)
    if brk is None:
        raise HTTPException(status_code=404, detail="break not found")
    return brk


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.get("/api/breaks")
def list_breaks() -> list[Break]:
    return list(data.breaks().values())


@app.get("/api/breaks/{break_id}")
def get_break(break_id: str) -> Break:
    return _get_break(break_id)


@app.post("/api/breaks/{break_id}/run")
def run_agent(
    break_id: str,
    llm: LLMClient = Depends(llm_dep),  # noqa: B008
    retriever: KeywordRetriever = Depends(retriever_dep),  # noqa: B008
) -> AgentState:
    state = graph.start(_get_break(break_id), llm, retriever)
    _RUNS[break_id] = state
    return state


@app.get("/api/breaks/{break_id}/run")
def get_run(break_id: str) -> AgentState:
    if break_id not in _RUNS:
        raise HTTPException(status_code=404, detail="no run for this break")
    return _RUNS[break_id]


@app.post("/api/breaks/{break_id}/approval")
def approve(break_id: str, req: ApprovalRequest) -> AgentState:
    state = _RUNS.get(break_id)
    if state is None:
        raise HTTPException(status_code=404, detail="no run for this break")
    try:
        _RUNS[break_id] = graph.resume(state, req)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    return _RUNS[break_id]
