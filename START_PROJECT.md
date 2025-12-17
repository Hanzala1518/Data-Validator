# Quick Start Guide - Provider Data Validation System

## Prerequisites Checklist

Before starting, ensure you have:
- [x] Python 3.10 or higher installed
- [x] Supabase account created
- [x] Tesseract OCR installed
- [x] Poppler Utils installed

## Installation Steps

### 1. Install System Dependencies

**Windows:**
```powershell
# Install Tesseract OCR
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
# Run installer and add to PATH

# Install Poppler
# Download from: https://github.com/oschwartz10612/poppler-windows/releases/
# Extract and add bin folder to PATH

# Verify installations
tesseract --version
pdfinfo -v
```

### 2. Setup Python Environment

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate

# Install dependencies
pip install -e .
```

### 3. Configure Supabase

Follow the detailed guide in [SUPABASE_SETUP.md](SUPABASE_SETUP.md)

**Quick version:**
1. Create project at [supabase.com](https://supabase.com)
2. Get connection string from Settings > Database
3. Update `.env` file with your credentials:
   ```env
   DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.YOUR_PROJECT_REF.supabase.co:5432/postgres
   ```

### 4. Initialize Database

```powershell
python scripts/setup_database.py
```

Expected output:
```
Setting up database schema...
Database connection successful
Executed: CREATE EXTENSION IF NOT EXISTS "uuid-ossp"...
Database schema created successfully!
```

### 5. Generate Demo Data (Optional)

```powershell
python scripts/seed_demo_data.py
```

This creates sample providers and PDFs in `demo_data/` folder.

### 6. Start the Application

**Terminal 1 - Backend API:**
```powershell
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```

Wait for: `Application startup complete`

**Terminal 2 - Frontend UI:**
```powershell
streamlit run frontend/app.py --server.port 5000 --server.address 0.0.0.0
```

Wait for: `You can now view your Streamlit app in your browser`

### 7. Access the Application

- **Frontend**: http://localhost:5000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Quick Test

1. Open http://localhost:5000
2. Go to "Upload" page
3. Upload `demo_data/demo_providers.csv`
4. Click "Start Validation"
5. Check "Dashboard" page for progress
6. Review results in "Validation Results" page

## Common Issues

**"Database connection failed"**
- Check your `.env` file has correct DATABASE_URL
- Verify Supabase project is active
- Check your internet connection

**"Tesseract not found"**
- Install Tesseract OCR
- Add to system PATH
- Restart terminal/IDE

**"Port already in use"**
- Kill process using the port: `netstat -ano | findstr :8000`
- Or change port in startup commands

**"Module not found"**
- Activate virtual environment: `.\venv\Scripts\Activate`
- Reinstall dependencies: `pip install -e .`

## Project Structure

```
├── backend/src/
│   ├── api/          # FastAPI routes
│   ├── agents/       # Validation agents
│   ├── services/     # Business logic
│   ├── models/       # Data models
│   └── utils/        # Helper functions
├── frontend/
│   ├── pages/        # Streamlit pages
│   └── components/   # UI components
├── scripts/          # Setup scripts
├── demo_data/        # Sample data
└── docs/             # Documentation
```

## Environment Variables Reference

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | Supabase connection string | Required |
| NPI_API_URL | NPI Registry API endpoint | https://npiregistry.cms.hhs.gov/api/?version=2.1 |
| AUTO_APPROVE_THRESHOLD | Min confidence for auto-approval | 0.80 |
| QA_THRESHOLD | Min confidence to avoid rejection | 0.50 |
| DEMO_MODE | Cache API responses for testing | true |

## Next Steps

- Read [ARCHITECTURE.md](docs/ARCHITECTURE.md) to understand the system
- Check [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for API details
- Review [SUPABASE_SETUP.md](SUPABASE_SETUP.md) for database configuration
- Customize validation thresholds in `.env`
- Add your own provider data

## Support

For issues:
1. Check logs in terminal output
2. Verify Supabase connection in dashboard
3. Test API at http://localhost:8000/docs
4. Review demo data format in `demo_data/demo_providers.csv`

Happy validating! 🏥
