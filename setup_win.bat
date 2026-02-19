@echo off
echo Setting up FocusGuard for Windows...

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH.
    pause
    exit /b
)

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
) else (
    echo Virtual environment already exists.
)

call venv\Scripts\activate
echo Installing dependencies...
pip install -r requirements.txt

echo Setup Complete!
echo To run the app:
echo   venv\Scripts\activate
echo   python -m exam_focus.main
pause
