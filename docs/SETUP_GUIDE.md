# Setup Guide

## Prerequisites

### System Requirements
- Python 3.10+
- Tesseract OCR (for PDF processing)
- Poppler Utils (for PDF to image conversion)

### Installing System Dependencies

On Replit, run in the Shell:
```bash
apt update && apt install tesseract-ocr poppler-utils
```

Or use the Nix package manager (already configured).

---

## Database Setup

### Using Replit PostgreSQL
1. The database is automatically provisioned
2. Environment variables are set automatically:
   - `DATABASE_URL`
   - `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`

### Initialize Schema
```bash
python scripts/setup_database.py
```

---

## Environment Variables

Create a `.env` file or set in Replit Secrets:

```env
# Database (auto-set by Replit)
DATABASE_URL=postgresql://...

# API Configuration
NPI_API_URL=https://npiregistry.cms.hhs.gov/api/?version=2.1

# Validation Thresholds
AUTO_APPROVE_THRESHOLD=0.80
QA_THRESHOLD=0.50

# Source Weights
WEIGHT_NPI=0.60
WEIGHT_OCR=0.25
WEIGHT_CSV=0.15

# Demo Mode (caches NPI responses)
DEMO_MODE=true

# CORS
CORS_ORIGINS=["*"]
```

---

## Running the Application

### Backend (FastAPI)
```bash
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```

### Frontend (Streamlit)
```bash
streamlit run frontend/app.py --server.port 5000 --server.address 0.0.0.0
```

---

## Demo Data

Generate sample data for testing:
```bash
python scripts/seed_demo_data.py
```

This creates:
- `demo_data/demo_providers.csv` - 50 sample providers
- `demo_data/pdfs/` - 10 sample PDF documents

---

## Testing

Run the test suite:
```bash
pytest backend/tests/ -v
```

---

## Deployment on Replit

1. Set up environment secrets in the Secrets tab
2. Run database setup script
3. The application will auto-start via workflows

### Webview Access
The Streamlit frontend is accessible via the Replit webview on port 5000.
