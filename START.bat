@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Creating a Python environment...
    python -m venv .venv
    if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing Streamlit. Internet is needed on the first run...
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 goto failed
)
echo Opening the demo at http://127.0.0.1:8502
".venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
if errorlevel 1 goto failed
exit /b 0

:failed
echo.
echo Could not start. Install Python 3.12 with "Add Python to PATH" enabled.
echo If Python is already installed, check the error above and the README.
pause
exit /b 1
