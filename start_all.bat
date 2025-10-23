@echo off
echo ========================================
echo    TEKISHO AI AVATAR SYSTEM STARTUP
echo ========================================
echo.

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org/
    pause
    exit /b 1
)

echo Starting all services...
echo.

REM Start Backend Server (Flask)
echo [1/3] Starting Backend Server...
start "Backend Server" cmd /k "cd /d %~dp0backend && python server.py"
timeout /t 3 /nobreak >nul

REM Start AI Agent
echo [2/3] Starting AI Agent...
start "AI Agent" cmd /k "cd /d %~dp0backend && python agent.py"
timeout /t 3 /nobreak >nul

REM Start Frontend (React)
echo [3/3] Starting Frontend...
start "Frontend" cmd /k "cd /d %~dp0website && npm run dev"

echo.
echo ========================================
echo    ALL SERVICES STARTED SUCCESSFULLY!
echo ========================================
echo.
echo Services running:
echo - Backend Server: http://localhost:5001
echo - AI Agent: Running in background
echo - Frontend: http://localhost:5173
echo - Avatar Chat: http://localhost:5173/avatar-chat
echo.
echo Press any key to open the Avatar Chat page...
pause >nul

REM Open the avatar chat page in default browser
start http://localhost:5173/avatar-chat

echo.
echo Avatar Chat page opened in your browser!
echo You can now interact with the AI avatar.
echo.
echo To stop all services, close the command windows.
pause

