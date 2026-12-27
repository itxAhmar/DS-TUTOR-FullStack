#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
echo "DS TUTOR FullStack - Starting..."
echo "[1/4] Installing backend requirements..."
python3 -m pip install --upgrade pip
python3 -m pip install -r backend/requirements.txt
echo "[2/4] Starting backend on http://127.0.0.1:8000 ..."
(cd backend && python3 -m uvicorn app.main:app --host 127.0.0.1 --port 8000) &
echo "[3/4] Starting frontend on http://127.0.0.1:5500 ..."
(cd frontend && python3 -m http.server 5500) &
sleep 3
echo "[4/4] Opening browser..."
(xdg-open http://127.0.0.1:5500 || open http://127.0.0.1:5500) 2>/dev/null || true
echo "Frontend: http://127.0.0.1:5500  Backend: http://127.0.0.1:8000  Docs: http://127.0.0.1:8000/docs"
wait
