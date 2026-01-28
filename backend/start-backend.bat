@echo off
echo ========================================
echo Starting Fitness App Backend
echo ========================================
echo.

cd /d "%~dp0"
echo Current directory: %CD%
echo.

echo Activating virtual environment...
call venv\Scripts\activate
echo.

echo Starting FastAPI server...
echo Backend will be available at: http://localhost:8000
echo API Docs will be available at: http://localhost:8000/docs
echo.
uvicorn app.main:app --reload

pause
