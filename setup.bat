@echo off
REM Setup script for Provider Data Validation System with Supabase

echo ================================================
echo Provider Data Validation System - Setup
echo ================================================
echo.

REM Check Python installation
echo [1/7] Checking Python installation...
py --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10 or higher from python.org
    pause
    exit /b 1
)
py --version
echo.

REM Check if virtual environment exists
echo [2/7] Setting up Python virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    py -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
) else (
    echo Virtual environment already exists
)
echo.

REM Activate virtual environment and install dependencies
echo [3/7] Installing Python dependencies...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

pip install -e .
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully
echo.

REM Check Tesseract
echo [4/7] Checking Tesseract OCR installation...
tesseract --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: Tesseract OCR not found!
    echo.
    echo Please install Tesseract OCR:
    echo 1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
    echo 2. Run the installer
    echo 3. Add to system PATH
    echo.
    echo You can continue setup, but OCR features will not work.
    echo.
) else (
    tesseract --version
    echo Tesseract OK
)
echo.

REM Check Poppler
echo [5/7] Checking Poppler Utils installation...
pdfinfo -v >nul 2>&1
if errorlevel 1 (
    echo WARNING: Poppler Utils not found!
    echo.
    echo Please install Poppler Utils:
    echo 1. Download from: https://github.com/oschwartz10612/poppler-windows/releases/
    echo 2. Extract the archive
    echo 3. Add bin folder to system PATH
    echo.
    echo You can continue setup, but PDF processing will not work.
    echo.
) else (
    pdfinfo -v
    echo Poppler OK
)
echo.

REM Check .env file
echo [6/7] Checking environment configuration...
if not exist ".env" (
    echo WARNING: .env file not found!
    echo.
    echo Creating .env file from template...
    copy .env.example .env >nul
    echo.
    echo IMPORTANT: You need to configure your Supabase credentials!
    echo.
    echo 1. Open .env file in a text editor
    echo 2. Follow instructions in SUPABASE_SETUP.md to get your connection string
    echo 3. Replace [YOUR-PASSWORD] and [YOUR-PROJECT-REF] in DATABASE_URL
    echo.
    echo Press any key when you've configured the .env file...
    pause >nul
) else (
    echo .env file exists
    findstr /C:"[YOUR-PASSWORD]" .env >nul
    if not errorlevel 1 (
        echo.
        echo WARNING: .env file contains placeholder values!
        echo Please update your Supabase credentials before continuing.
        echo.
        echo Press any key to continue anyway...
        pause >nul
    ) else (
        echo .env file appears to be configured
    )
)
echo.

REM Create data directories
echo [7/7] Creating data directories...
if not exist "backend\data\uploads" mkdir backend\data\uploads
if not exist "backend\data\processed" mkdir backend\data\processed
if not exist "backend\data\cache" mkdir backend\data\cache
echo Data directories created
echo.

echo ================================================
echo Setup Complete!
echo ================================================
echo.
echo Next steps:
echo.
echo 1. Configure Supabase (if not done):
echo    - Read SUPABASE_SETUP.md for detailed instructions
echo    - Update .env file with your credentials
echo.
echo 2. Initialize database schema:
echo    py scripts\setup_database.py
echo.
echo 3. (Optional) Generate demo data:
echo    py scripts\seed_demo_data.py
echo.
echo 4. Start the application:
echo    Terminal 1: uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
echo    Terminal 2: streamlit run frontend/app.py --server.port 5000
echo.
echo 5. Open http://localhost:5000 in your browser
echo.
echo For detailed instructions, see START_PROJECT.md
echo.
echo Press any key to exit...
pause >nul
