@echo off
REM Initialize Supabase database schema

echo Initializing Supabase Database...
echo.

call venv\Scripts\activate.bat
py scripts\setup_database.py

if errorlevel 1 (
    echo.
    echo ERROR: Database initialization failed!
    echo.
    echo Please check:
    echo 1. Your .env file has correct DATABASE_URL
    echo 2. Your Supabase project is active
    echo 3. Your internet connection is working
    echo.
) else (
    echo.
    echo Database initialized successfully!
    echo.
    echo You can now:
    echo 1. Generate demo data: py scripts\seed_demo_data.py
    echo 2. Start the backend: start-backend.bat
    echo 3. Start the frontend: start-frontend.bat
    echo.
)

pause
