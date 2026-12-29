def test_health(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_list_breaks(client):
    resp = client.get("/api/breaks")
    assert resp.status_code == 200
    assert {b["break_id"] for b in resp.json()} >= {"B-001", "B-002", "B-003"}


def test_unknown_break_returns_404(client):
    assert client.get("/api/breaks/NOPE").status_code == 404


def test_run_then_approve(client):
    run = client.post("/api/breaks/B-001/run").json()
    assert run["status"] == "awaiting_approval"
    assert run["proposed_message"]

    done = client.post(
        "/api/breaks/B-001/approval", json={"decision": "approve", "reviewer": "analyst-1"}
    ).json()
    assert done["status"] == "done"
    assert done["approved_by"] == "analyst-1"


def test_approval_without_run_is_404(client):
    resp = client.post("/api/breaks/B-002/approval", json={"decision": "approve", "reviewer": "x"})
    assert resp.status_code in (404, 409)
