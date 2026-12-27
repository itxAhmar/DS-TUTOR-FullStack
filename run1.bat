@echo off
title DS TUTOR FullStack
cd /d %~dp0
echo ==========================================
echo   DS TUTOR FullStack - Starting...
echo ==========================================
echo.
echo [1/4] Installing backend requirements...
python -m pip install --upgrade pip
python -m pip install -r backend\requirements.txt
if errorlevel 1 (
  echo.
  echo Python not found or install failed.
  echo Please install Python 3.10+ from https://www.python.org and tick "Add Python to PATH".
  pause
  exit /b 1
)
echo.
echo [2/4] Starting backend (FastAPI) on http://127.0.0.1:8000 ...
start "DS TUTOR Backend" cmd /k "cd /d %~dp0backend && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000"
timeout /t 3 /nobreak >nul
echo.
echo [3/4] Starting frontend on http://127.0.0.1:5500 ...
start "DS TUTOR Frontend" cmd /k "cd /d %~dp0frontend && python -m http.server 5500"
timeout /t 2 /nobreak >nul
echo.
echo [4/4] Opening DS TUTOR in your browser...
start http://127.0.0.1:5500
echo.
echo DS TUTOR is running:
echo   Frontend : http://127.0.0.1:5500
echo   Backend  : http://127.0.0.1:8000
echo   API Docs : http://127.0.0.1:8000/docs
echo.
echo Keep the Backend and Frontend windows open while using DS TUTOR.
echo Close those windows to stop.
pause
