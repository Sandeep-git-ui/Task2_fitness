@echo off
echo ========================================
echo Starting Fitness App Frontend
echo ========================================
echo.

cd /d "%~dp0"
echo Current directory: %CD%
echo.

echo Installing dependencies...
call npm install
echo.

echo Starting development server...
echo Frontend will be available at: http://localhost:5173
echo.
call npm run dev

pause
