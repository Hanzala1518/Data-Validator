@echo off
REM Start frontend server for Provider Data Validation System

echo Starting Frontend UI Server...
echo.
echo Frontend will be available at: http://localhost:5000
echo.

cd /d "%~dp0"
set PYTHONPATH=%cd%
call venv\Scripts\activate.bat
python -m streamlit run frontend/app.py --server.port 5000 --server.address 0.0.0.0
