import os
import tempfile

os.environ["DS_TUTOR_DB"] = tempfile.mktemp(suffix=".db")

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_binary_search():
    r = client.post("/api/search/binary", json={"values": [2, 5, 8, 12, 16, 23, 38], "target": 16})
    assert r.json()["found"] is True and r.json()["index"] == 4


def test_linear_search_missing():
    r = client.post("/api/search/linear", json={"values": [1, 2, 3], "target": 9})
    assert r.json()["found"] is False


def test_sorts():
    for name in ("bubble", "selection", "merge", "quick"):
        r = client.post(f"/api/sort/{name}", json={"values": [5, 2, 8, 1, 9, 3]})
        assert r.json()["sorted"] == [1, 2, 3, 5, 8, 9], name


def test_stack_queue():
    assert client.post("/api/stack", json={"values": [1, 2, 3]}).json()["pop"] == 3
    assert client.post("/api/queue", json={"values": [1, 2, 3]}).json()["dequeue"] == 1


def test_bst_inorder_sorted():
    r = client.post("/api/tree/bst", json={"values": [50, 30, 70, 20, 40]})
    assert r.json()["inorder"] == [20, 30, 40, 50, 70]


def test_graph_bfs_dfs():
    g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert client.post("/api/graph/bfs", json={"graph": g, "start": "A"}).json()["order"] == ["A", "B", "C", "D"]
    assert client.post("/api/graph/dfs", json={"graph": g, "start": "A"}).json()["order"][0] == "A"


def test_quiz_results_roundtrip():
    client.post("/api/quiz/results", json={"student": "Muhammad Ahmar", "quiz": "DSA Basics", "score": 9, "total": 10})
    rows = client.get("/api/quiz/results").json()
    assert any(r["student"] == "Muhammad Ahmar" and r["score"] == 9 for r in rows)


def test_records_roundtrip():
    client.post("/api/records", json={"kind": "note", "title": "Stack", "data": "LIFO"})
    rows = client.get("/api/records", params={"kind": "note"}).json()
    assert any(r["title"] == "Stack" for r in rows)
