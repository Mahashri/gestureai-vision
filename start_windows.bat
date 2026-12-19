@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul || (echo Python launcher not found. Install Python 3.11 and retry.& pause & exit /b 1)
where node >nul 2>nul || (echo Node.js is not installed. Install Node.js 20+ and retry.& pause & exit /b 1)
if not exist "backend\.venv" py -3.11 -m venv backend\.venv
call backend\.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r backend\requirements.txt
start "GestureAI Backend" cmd /k "cd /d %~dp0backend && .venv\Scripts\activate && uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"
cd /d "%~dp0frontend"
if not exist node_modules npm install
npm run dev
