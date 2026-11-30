@echo off
setlocal
cd /d "%~dp0"

set PORT=8000
if not "%~1"=="" set PORT=%~1

if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment not found. Run:
    echo   python -m venv .venv ^&^& .venv\Scripts\python.exe -m pip install -r requirements.txt
    exit /b 1
)

for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":%PORT% .*LISTENING"') do (
    echo Port %PORT% is in use by PID %%P - killing it
    taskkill /F /PID %%P >nul 2>&1
)

echo Starting server at http://127.0.0.1:%PORT%
".venv\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port %PORT%
