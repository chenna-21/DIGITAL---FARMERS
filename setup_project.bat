@echo off
echo ===================================================
echo      AgriBot Project Setup & Repair Script
echo ===================================================
echo.

echo [1/2] Setting up Frontend...
cd frontend
if not exist "package.json" (
    echo ERROR: package.json not found in frontend folder!
    pause
    exit
)
echo Installing Frontend Dependencies (npm)...
call npm install
if %ERRORLEVEL% NEQ 0 (
    echo Error installing frontend dependencies.
    pause
    exit
)
cd ..
echo Frontend setup complete.
echo.

echo [2/2] Setting up Backend...
cd backend
if not exist "venv313" (
    echo Creating Python Virtual Environment (venv313)...
    python -m venv venv313
)
echo Installing Backend Dependencies (pip)...
call venv313\Scripts\activate.bat
pip install -r requirements.txt
pip install langchain langchain-community langchain-core langchain-groq langsmith packaging numpy
cd ..
echo Backend setup complete.
echo.

echo ===================================================
echo           SETUP SUCCESSFUL!
echo ===================================================
echo.
echo You can now start the application by running:
echo    start_app.bat
echo.
pause
