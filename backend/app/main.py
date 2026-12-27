"""DS TUTOR backend — FastAPI service.

Optional companion to the offline frontend. Provides algorithm APIs with
step traces, a Smart Quiz records API and a simple records store backed by
SQLite. No accounts, no passwords, no secrets: this is a local learning API.

Run:  uvicorn app.main:app --host 127.0.0.1 --port 8000
Docs: http://127.0.0.1:8000/docs
"""
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from . import algorithms as algo

VERSION = "5.0.0"
DB_PATH = Path(os.environ.get("DS_TUTOR_DB", Path(__file__).resolve().parent.parent / "ds_tutor.db"))

app = FastAPI(title="DS TUTOR API", version=VERSION,
              description="Data Structures & Algorithms learning API for DS TUTOR.")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("""CREATE TABLE IF NOT EXISTS quiz_results(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student TEXT NOT NULL, quiz TEXT NOT NULL,
            score REAL NOT NULL, total REAL NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL, title TEXT NOT NULL, data TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
        yield conn
        conn.commit()
    finally:
        conn.close()


class ValuesRequest(BaseModel):
    values: list[float] = Field(..., max_length=200)
    target: float | None = None


class GraphRequest(BaseModel):
    graph: dict[str, list[str]]
    start: str


class QuizResult(BaseModel):
    student: str
    quiz: str
    score: float
    total: float


class Record(BaseModel):
    kind: str
    title: str
    data: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "DS TUTOR API", "version": VERSION}


@app.get("/")
def root():
    return {"name": "DS TUTOR API", "version": VERSION, "docs": "/docs",
            "frontend": "Open frontend/index.html or the live site; it works fully offline without this backend."}


SEARCH = {"linear": algo.linear_search, "binary": algo.binary_search}
SORT = {"bubble": algo.bubble_sort, "selection": algo.selection_sort,
        "merge": algo.merge_sort, "quick": algo.quick_sort}


@app.post("/api/search/{name}")
def search(name: str, req: ValuesRequest):
    if name not in SEARCH:
        raise HTTPException(404, f"Unknown search '{name}'. Use: {sorted(SEARCH)}")
    if req.target is None:
        raise HTTPException(422, "target is required")
    return SEARCH[name](req.values, req.target)


@app.post("/api/sort/{name}")
def sort(name: str, req: ValuesRequest):
    if name not in SORT:
        raise HTTPException(404, f"Unknown sort '{name}'. Use: {sorted(SORT)}")
    return SORT[name](req.values)


@app.post("/api/stack")
def stack_demo(req: ValuesRequest):
    s, trace = algo.Stack(), []
    for v in req.values:
        trace.append({"push": v, "stack": s.push(v)})
    return {"trace": trace, "peek": s.peek(), "pop": s.pop()}


@app.post("/api/queue")
def queue_demo(req: ValuesRequest):
    q, trace = algo.Queue(), []
    for v in req.values:
        trace.append({"enqueue": v, "queue": q.enqueue(v)})
    return {"trace": trace, "dequeue": q.dequeue()}


@app.post("/api/tree/bst")
def bst(req: ValuesRequest):
    return algo.bst_insert(req.values)


@app.post("/api/graph/bfs")
def graph_bfs(req: GraphRequest):
    return algo.bfs(req.graph, req.start)


@app.post("/api/graph/dfs")
def graph_dfs(req: GraphRequest):
    return algo.dfs(req.graph, req.start)


@app.post("/api/quiz/results")
def add_quiz_result(result: QuizResult):
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO quiz_results(student, quiz, score, total) VALUES (?,?,?,?)",
            (result.student, result.quiz, result.score, result.total))
        return {"id": cur.lastrowid, **result.model_dump()}


@app.get("/api/quiz/results")
def list_quiz_results():
    with db() as conn:
        rows = conn.execute("SELECT * FROM quiz_results ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]


@app.post("/api/records")
def add_record(record: Record):
    with db() as conn:
        cur = conn.execute("INSERT INTO records(kind, title, data) VALUES (?,?,?)",
                           (record.kind, record.title, record.data))
        return {"id": cur.lastrowid, **record.model_dump()}


@app.get("/api/records")
def list_records(kind: str | None = None):
    with db() as conn:
        if kind:
            rows = conn.execute("SELECT * FROM records WHERE kind=? ORDER BY id DESC", (kind,)).fetchall()
        else:
            rows = conn.execute("SELECT * FROM records ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]
