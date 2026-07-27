@echo off
REM CompliAI - Quick Start Script for Windows

echo ==========================================
echo CompliAI - Quick Start Setup (Windows)
echo ==========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo [OK] %PYTHON_VERSION%

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo Error: Node.js is not installed or not in PATH
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
echo [OK] Node %NODE_VERSION%

echo.
echo Setting up Backend...

cd backend

REM Create virtual environment
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt >nul 2>&1

REM Create .env if it doesn't exist
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo [WARNING] Please update backend\.env with your database URL and Groq API key
)

cd ..
echo [OK] Backend setup complete
echo.

echo Setting up Frontend...

cd frontend

REM Create .env if it doesn't exist
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
)

REM Install dependencies
echo Installing Node dependencies...
call npm install >nul 2>&1

cd ..
echo [OK] Frontend setup complete
echo.

echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo Next steps:
echo.
echo 1. Configure Backend Environment
echo    Edit: backend\.env
echo    Required:
echo    - DATABASE_URL (MySQL connection string)
echo    - GROQ_API_KEY (from https://console.groq.com/keys)
echo.
echo 2. Start Backend Server (in one command prompt)
echo    cd backend
echo    venv\Scripts\activate.bat
echo    uvicorn app.main:app --reload
echo.
echo 3. Start Frontend Server (in another command prompt)
echo    cd frontend
echo    npm run dev
echo.
echo 4. Open Application
echo    http://localhost:3000
echo.
echo For detailed setup, see: docs\SETUP_GUIDE.md
echo.
pause
