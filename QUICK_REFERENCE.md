# 🎯 Quick Reference - Provider Data Validator

## 🚀 Setup Checklist

```
☐ 1. Create Supabase project at https://supabase.com
☐ 2. Copy connection string from Settings > Database
☐ 3. Update .env with your DATABASE_URL
☐ 4. Run: .\init-database.bat
☐ 5. Run: .\start-backend.bat (Terminal 1)
☐ 6. Run: .\start-frontend.bat (Terminal 2)
☐ 7. Open: http://localhost:5000
```

## 📝 Essential Commands

### Start Application
```powershell
# Terminal 1 - Backend
.\start-backend.bat

# Terminal 2 - Frontend  
.\start-frontend.bat
```

### Database Operations
```powershell
# Initialize schema
.\init-database.bat

# Generate demo data
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe scripts/seed_demo_data.py
```

### Manual Start (if batch files don't work)
```powershell
# Backend
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe -m uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload

# Frontend
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe -m streamlit run frontend/app.py --server.port 5000
```

## 🌐 Application URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:5000 | Main UI |
| Backend | http://localhost:8000 | API Server |
| API Docs | http://localhost:8000/docs | Swagger UI |
| Supabase | https://supabase.com/dashboard | Database Dashboard |

## 📁 Important Files

```
.env                    # Your credentials (EDIT THIS FIRST!)
SETUP_COMPLETE.md       # Full setup guide  
SUPABASE_SETUP.md       # Detailed Supabase instructions
START_PROJECT.md        # Getting started guide

backend/src/config.py   # App configuration
backend/src/database.py # Database connection
scripts/setup_database.py # Schema creation
demo_data/              # Sample data for testing
```

## 🔑 Environment Variables (.env)

```env
# REQUIRED - Get from Supabase
DATABASE_URL=postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres

# Optional - Defaults provided
AUTO_APPROVE_THRESHOLD=0.80
QA_THRESHOLD=0.50
DEMO_MODE=true
```

## 🎨 UI Pages

1. **Upload** - Upload CSV and PDF files
2. **Dashboard** - View job progress and metrics
3. **Validation Results** - Review validated providers
4. **QA Queue** - Manual review of uncertain cases
5. **Export** - Download results as CSV/PDF

## 🔧 System Requirements

### Python Packages (✅ Already Installed)
- FastAPI, Uvicorn (backend)
- Streamlit (frontend)
- psycopg2-binary (database)
- pandas, numpy (data processing)

### System Dependencies (❗ You Need to Install)
- **Tesseract OCR** - For PDF text extraction
  - Download: https://github.com/UB-Mannheim/tesseract/wiki
- **Poppler Utils** - For PDF to image conversion
  - Download: https://github.com/oschwartz10612/poppler-windows/releases/

## 🐛 Common Issues

| Problem | Solution |
|---------|----------|
| Database connection failed | Update DATABASE_URL in .env |
| Module not found | Activate venv: .\venv\Scripts\Activate.ps1 |
| Port already in use | Kill process or change port |
| Tesseract not found | Install Tesseract + add to PATH |

## 📊 CSV Format Required

```csv
provider_id,name,address,phone,specialty,npi,license_number
P001,Dr. John Smith,123 Main St,555-1234,Cardiology,1234567890,MD12345
```

## 🔍 Testing the System

```powershell
# 1. Generate demo data
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe scripts/seed_demo_data.py

# 2. Start application (2 terminals)
.\start-backend.bat
.\start-frontend.bat

# 3. Test in browser
# - Open http://localhost:5000
# - Upload demo_data/demo_providers.csv
# - Click "Start Validation"
# - View results in Dashboard
```

## 🎓 How It Works

1. **Upload** - CSV file with provider data (+ optional PDFs)
2. **Validation** - System checks against NPI Registry API
3. **OCR** - Extracts data from PDF documents
4. **Scoring** - Calculates confidence scores (0-1)
5. **Decision** - Auto-approve (>0.80), QA (0.50-0.80), or reject (<0.50)
6. **Review** - Human reviews uncertain cases
7. **Export** - Download validated data

## 📈 Confidence Scoring

| Score | Decision | Action |
|-------|----------|--------|
| ≥ 0.80 | Auto-approve | Automatically accepted |
| 0.50 - 0.79 | QA Required | Sent to human review |
| < 0.50 | Reject | Marked as rejected |

## 🔐 Security Notes

- **Never commit .env to git** (already in .gitignore)
- **Use different Supabase projects** for dev/prod
- **Enable RLS** in Supabase for production
- **Rotate database password** periodically

## 🎯 Quick Workflow

```
1. Upload CSV → 2. Process → 3. Review Dashboard → 4. Check QA Queue → 5. Export
```

---

**Ready to Start?** → Open [SETUP_COMPLETE.md](SETUP_COMPLETE.md) for step-by-step instructions!
