@echo off
REM Start backend server for Provider Data Validation System

echo Starting Backend API Server...
echo.
echo Backend will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.

cd /d "%~dp0"
set PYTHONPATH=%cd%
call venv\Scripts\activate.bat
python -m uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
