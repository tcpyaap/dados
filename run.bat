@echo off
echo ========================================
echo   YT Transcriber - Local Server
echo ========================================
echo.

if exist venv\Scripts\activate.bat (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

echo Starting server at http://127.0.0.1:8000
echo.
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 --reload-dir app --reload-dir static
