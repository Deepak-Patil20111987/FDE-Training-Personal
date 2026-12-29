# Settlement Desk Copilot (SDC)

SDC is a multi-step AI copilot that helps settlement analysts at Northbridge Securities (a fictional firm) clear trade breaks faster. A human approves every outbound message and every write.

## Layout

```
sdc/
  docs/           01-discovery … 07-runbook (the sprint deliverables)
  data/           synthetic data pack (trades, SSIs, breaks, SOPs)
  src/sdc/
    agent/        graph.py  state.py  nodes/   (intake → … → approve → act → log)
    llm/          Bedrock Converse client + structured triage
    rag/          ingest.py  retriever.py
    mcp_servers/  trade_lookup/  ssi_lookup/
    integrations/ settlement_batch.py (legacy core: batch out, response in)
    guardrails/   redaction (Bedrock Guardrails later)
    observability/ logging (Langfuse later)
    api/          FastAPI app for the ops console
  frontend/       React + Vite + TypeScript ops console (Vitest tests)
  infra/          CDK or Terraform
  evals/          golden_set.jsonl  run_evals.py
  tests/          pytest
```

## Backend (Python, uv)

```bash
cd sdc
uv sync                                   # create .venv and install deps
cp .env.example .env                      # mock LLM by default
uv run ruff check . && uv run ruff format --check .
uv run pytest
uv run uvicorn sdc.api.app:app --reload   # http://localhost:8000/docs
uv run python evals/run_evals.py
```

Add dependencies with `uv add <pkg>` (runtime) or `uv add --dev <pkg>` (dev only). Commit the changes to `pyproject.toml` and `uv.lock`.

To call Bedrock for real, set `SDC_USE_MOCK_LLM=false` and use AWS credentials that have Bedrock access.

## Frontend (React)

```bash
cd sdc/frontend
npm install
npm run dev        # http://localhost:5173, proxies /api to :8000
npm test           # Vitest + Testing Library
npm run typecheck
npm run build
```

## Conventions

- Keep PRs small, one per increment. Someone in a different role reviews each one.
- Never commit real client data, secrets or keys. Account numbers are redacted from logs.
- Disclose AI-assisted commits in the PR description.
- Once the eval gate exists (Sprint 4), any PR that changes prompts or retrieval must run the offline eval.

## Team roles (update every sprint)

| Member | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|---|---|---|---|---|
| M1 | Client Lead | Trust & Eval | Platform | Builder |
| M2 | Architect | Client Lead | Trust & Eval | Platform |
| M3 | Builder | Architect | Client Lead | Trust & Eval |
| M4 | Platform | Builder | Architect | Client Lead |
| M5 | Trust & Eval | Platform | Builder | Architect |
