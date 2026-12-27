# DS TUTOR Backend

FastAPI service: algorithm APIs with step traces, Smart Quiz results and
records (SQLite). Optional — the frontend/live versions run fully offline
without it.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- Health: http://127.0.0.1:8000/health
- Docs: http://127.0.0.1:8000/docs
- Tests: `pip install pytest httpx && python -m pytest tests -q`

No accounts or secrets. Database file `ds_tutor.db` is created locally
(override with `DS_TUTOR_DB` environment variable).
