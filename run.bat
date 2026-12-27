@echo off
title DS TUTOR
cd /d %~dp0
echo Starting DS TUTOR...
where python >nul 2>nul
if %errorlevel%==0 (
  python -c "import fastapi,uvicorn" >nul 2>nul
  if %errorlevel%==0 (
    echo Backend: http://127.0.0.1:8000/docs
    start "DS TUTOR Backend" cmd /k "cd backend && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000"
  ) else (
    echo Backend dependencies not installed - opening offline frontend only.
    echo Full-stack: cd backend ^& pip install -r requirements.txt
  )
) else (
  echo Python not found - opening offline frontend only.
)
start "" "frontend\index.html"
