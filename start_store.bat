@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment not found. Creating .venv and installing dependencies...
    python3.15 -m venv .venv 2>nul || python -m venv .venv
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
)

netstat -ano | findstr ":8000 " | findstr "LISTENING" >nul
if %errorlevel%==0 (
    echo Gadget Grove is already running at http://127.0.0.1:8000/
    start "" http://127.0.0.1:8000/
    pause
    exit /b 0
)

echo Applying any pending migrations...
".venv\Scripts\python.exe" manage.py migrate --noinput

echo Starting Gadget Grove at http://127.0.0.1:8000/ ...
echo Press Ctrl+C in this window to stop the server.
start "" http://127.0.0.1:8000/
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8000
pause
