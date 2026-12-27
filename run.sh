#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
echo "Starting DS TUTOR..."
if command -v python3 >/dev/null && python3 -c "import fastapi,uvicorn" 2>/dev/null; then
  echo "Backend: http://127.0.0.1:8000/docs"
  (cd backend && python3 -m uvicorn app.main:app --host 127.0.0.1 --port 8000 &)
else
  echo "Backend dependencies not installed - opening offline frontend only."
  echo "Full-stack: cd backend && pip install -r requirements.txt"
fi
if command -v xdg-open >/dev/null; then xdg-open frontend/index.html;
elif command -v open >/dev/null; then open frontend/index.html;
else echo "Open frontend/index.html in your browser."; fi
