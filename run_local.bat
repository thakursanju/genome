@echo off
echo ============================================================
echo   PrecisionChain - Local Development Setup
echo ============================================================
echo.

cd /d "%~dp0"

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

:: Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Install/upgrade pip
python -m pip install --upgrade pip --quiet

:: Install dependencies
echo Installing dependencies...
pip install flask flask-cors --quiet

:: Start the server
echo.
echo ============================================================
echo   Starting PrecisionChain Server...
echo   Open your browser to: http://localhost:5000
echo   Press Ctrl+C to stop the server
echo ============================================================
echo.

python app.py

pause
