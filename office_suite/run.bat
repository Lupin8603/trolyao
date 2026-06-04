@echo off
title Office Suite - Starting...
echo ============================================
echo    Office Suite - Pro Max Edition
echo    Word / Excel / PowerPoint / AI Chat
echo ============================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.10+
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt --quiet

echo.
echo Starting Office Suite...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] Application crashed. Check the error above.
    pause
)
