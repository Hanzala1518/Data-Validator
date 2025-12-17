# Provider Data Validation System

An AI-powered healthcare provider data validation system that automates the verification of provider directory data using multiple sources.

## Features

- **NPI Registry Integration**: Real-time validation against the official NPI Registry API
- **OCR Document Processing**: Extract and validate data from scanned PDF documents using Tesseract
- **Fuzzy Matching**: Intelligent name, address, and phone matching with confidence scoring
- **Human-in-the-Loop QA**: Route uncertain cases to human reviewers
- **Batch Processing**: Process up to 200 providers in parallel
- **Export Capabilities**: Generate CSV and PDF reports

## Quick Start

### 1. Install Dependencies
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -e .
```

### 2. Configure Database
Create a `.env` file with your Supabase credentials:
```env
DATABASE_URL=postgresql://postgres:password@db.xxx.supabase.co:5432/postgres
```

### 3. Initialize Database
```bash
python scripts/setup_database.py
```

### 4. Generate Demo Data (Optional)
```bash
python scripts/seed_demo_data.py
```

### 5. Run the Application

**Backend:**
```bash
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend:**
```bash
streamlit run frontend/app.py --server.port 5000
```

### 6. Access the Application
- Frontend: http://localhost:5000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Usage

1. **Upload**: Upload a CSV file with provider data and optional PDF documents
2. **Process**: Start the validation job to process providers in parallel
3. **Review**: Check the dashboard for progress and review QA queue items
4. **Export**: Download validated data as CSV or PDF

## CSV Format

| Column | Description |
|--------|-------------|
| provider_id | Unique identifier |
| name | Provider full name |
| address | Practice address |
| phone | Contact phone |
| specialty | Medical specialty |
| npi | National Provider Identifier |
| license_number | State license |

## API Documentation

See [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for full API reference.

## Architecture

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for system design details.

## Project Structure

```
├── backend/
│   ├── src/
│   │   ├── api/          # FastAPI routes
│   │   ├── agents/       # AI validation agents
│   │   ├── models/       # Pydantic models
│   │   ├── services/     # Business logic
│   │   └── utils/        # Helper functions
│   └── tests/            # Pytest tests
├── frontend/
│   ├── pages/            # Streamlit pages
│   ├── components/       # UI components
│   └── utils/            # Frontend utilities
├── scripts/              # Setup scripts
└── docs/                 # Documentation
```

## Technology Stack

- **Backend**: FastAPI, Python 3.11
- **Frontend**: Streamlit
- **Database**: PostgreSQL
- **AI/Processing**: RapidFuzz, Tesseract OCR, pdf2image
- **External API**: NPI Registry

## License

MIT License
