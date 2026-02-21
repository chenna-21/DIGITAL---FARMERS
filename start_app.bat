@echo off
echo Starting AgriBot Application...

:: Kill any existing processes on ports 8000 (Backend) and 5173 (Frontend)
echo Cleaning up ports...
netstat -ano | findstr :8000 >nul && (
    for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do taskkill /f /pid %%a >nul 2>&1
)
netstat -ano | findstr :5173 >nul && (
    for /f "tokens=5" %%a in ('netstat -aon ^| find ":5173" ^| find "LISTENING"') do taskkill /f /pid %%a >nul 2>&1
)

:: Start Backend (Real - Python 3.13)
echo Starting Backend...
if exist "backend\venv313\Scripts\python.exe" (
    echo Using Python 3.13 Environment
    start "AgriBot Backend" cmd /k "cd backend && venv313\Scripts\python main.py"
) else (
    echo Python 3.13 venv not found, falling back...
    start "AgriBot Backend" cmd /k "cd backend && python mock_main.py"
)

:: Wait for backend to initialize
timeout /t 5 /nobreak >nul

:: Start Frontend in a new window
echo Starting Frontend...
start "AgriBot Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ===================================================
echo AgriBot is running!
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:8000
echo ===================================================
echo.
pause
