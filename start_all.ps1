# Tekisho AI Avatar System Startup Script
# PowerShell version for better compatibility

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   TEKISHO AI AVATAR SYSTEM STARTUP" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Node.js is installed
try {
    $nodeVersion = node --version 2>$null
    Write-Host "✓ Node.js found: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ ERROR: Node.js is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Node.js from https://nodejs.org/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if Python is installed
try {
    $pythonVersion = python --version 2>$null
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org/" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Starting all services..." -ForegroundColor Yellow
Write-Host ""

# Get the script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Start Backend Server (Flask)
Write-Host "[1/3] Starting Backend Server..." -ForegroundColor Cyan
$backendJob = Start-Job -ScriptBlock {
    Set-Location $using:scriptDir\backend
    python server.py
}
Write-Host "✓ Backend Server started (Job ID: $($backendJob.Id))" -ForegroundColor Green

# Start AI Agent
Write-Host "[2/3] Starting AI Agent..." -ForegroundColor Cyan
$agentJob = Start-Job -ScriptBlock {
    Set-Location $using:scriptDir\backend
    python agent.py
}
Write-Host "✓ AI Agent started (Job ID: $($agentJob.Id))" -ForegroundColor Green

# Start Frontend (React)
Write-Host "[3/3] Starting Frontend..." -ForegroundColor Cyan
$frontendJob = Start-Job -ScriptBlock {
    Set-Location $using:scriptDir\website
    npm run dev
}
Write-Host "✓ Frontend started (Job ID: $($frontendJob.Id))" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   ALL SERVICES STARTED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Services running:" -ForegroundColor White
Write-Host "- Backend Server: http://localhost:5001" -ForegroundColor Yellow
Write-Host "- AI Agent: Running in background" -ForegroundColor Yellow
Write-Host "- Frontend: http://localhost:5173" -ForegroundColor Yellow
Write-Host "- Avatar Chat: http://localhost:5173/avatar-chat" -ForegroundColor Yellow
Write-Host ""

# Wait a moment for services to start
Write-Host "Waiting for services to initialize..." -ForegroundColor Gray
Start-Sleep -Seconds 5

# Open the avatar chat page
Write-Host "Opening Avatar Chat page..." -ForegroundColor Cyan
Start-Process "http://localhost:5173/avatar-chat"

Write-Host ""
Write-Host "Avatar Chat page opened in your browser!" -ForegroundColor Green
Write-Host "You can now interact with the AI avatar." -ForegroundColor Green
Write-Host ""
Write-Host "To stop all services, press Ctrl+C or close this window." -ForegroundColor Yellow
Write-Host ""

# Keep the script running and show job status
try {
    while ($true) {
        Write-Host "Services Status:" -ForegroundColor Cyan
        Write-Host "- Backend: $(if ($backendJob.State -eq 'Running') {'Running'} else {'Stopped'})" -ForegroundColor $(if ($backendJob.State -eq 'Running') {'Green'} else {'Red'})
        Write-Host "- Agent: $(if ($agentJob.State -eq 'Running') {'Running'} else {'Stopped'})" -ForegroundColor $(if ($agentJob.State -eq 'Running') {'Green'} else {'Red'})
        Write-Host "- Frontend: $(if ($frontendJob.State -eq 'Running') {'Running'} else {'Stopped'})" -ForegroundColor $(if ($frontendJob.State -eq 'Running') {'Green'} else {'Red'})
        Write-Host ""
        Write-Host "Press Ctrl+C to stop all services..." -ForegroundColor Yellow
        Start-Sleep -Seconds 10
    }
} catch {
    Write-Host ""
    Write-Host "Stopping all services..." -ForegroundColor Red
    Stop-Job $backendJob, $agentJob, $frontendJob
    Remove-Job $backendJob, $agentJob, $frontendJob
    Write-Host "All services stopped." -ForegroundColor Green
}

