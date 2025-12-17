# Provider Data Validation System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.124+-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.52+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

An AI-powered healthcare provider data validation system that automates verification of provider directory data using NPI Registry, OCR processing, and intelligent fuzzy matching.

[Features](#features) • [Quick Start](#quick-start) • [Documentation](#documentation) • [Architecture](#architecture) • [Contributing](#contributing)

</div>

---

## 🌟 Features

- **🔍 NPI Registry Integration** - Real-time validation against the official CMS NPI Registry API
- **📄 OCR Document Processing** - Extract and validate data from scanned PDF documents using Tesseract
- **🎯 Fuzzy Matching** - Intelligent name, address, and phone matching with confidence scoring
- **👥 Human-in-the-Loop QA** - Route uncertain cases to human reviewers
- **⚡ Batch Processing** - Process up to 200 providers in parallel with configurable workers
- **📊 Export Capabilities** - Generate CSV and PDF reports with validation results
- **🗄️ Supabase Backend** - PostgreSQL database with automatic backups
- **📈 Real-time Dashboard** - Monitor validation progress and metrics

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Tesseract OCR (for PDF processing)
- Poppler Utils (for PDF to image conversion)
- Supabase account (free tier available)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/provider-data-validator.git
cd provider-data-validator
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -e .
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your Supabase credentials
```

5. **Initialize database**
```bash
python scripts/setup_database.py
```

6. **Start the application**
```bash
# Terminal 1 - Backend
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Frontend
streamlit run frontend/app.py --server.port 5000
```

7. **Access the application**
- Frontend UI: http://localhost:5000
- Backend API: http://localhost:8000/docs

## 📖 Documentation

- **[Setup Guide](docs/SETUP_GUIDE.md)** - Detailed installation instructions
- **[Architecture](docs/ARCHITECTURE.md)** - System design and data flow
- **[API Documentation](docs/API_DOCUMENTATION.md)** - Complete API reference
- **[Supabase Setup](SUPABASE_SETUP.md)** - Database configuration guide

## 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit     │
│   Frontend      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   FastAPI       │
│   Backend       │
└────────┬────────┘
         │
    ┌────┼────┐
    ▼    ▼    ▼
┌────┐ ┌────┐ ┌────────┐
│ AI │ │ DB │ │ NPI    │
│ AI │ │ DB │ │ NPI    │
│Agen│ │Supa│ │Registr │
│ts  │ │base│ │y API   │
└────┘ └────┘ └────────┘
```

### Technology Stack

- **Backend**: FastAPI, Python 3.10+
- **Frontend**: Streamlit
- **Database**: PostgreSQL (Supabase)
- **AI/Processing**: RapidFuzz, Tesseract OCR, pdf2image
- **External API**: CMS NPI Registry

## 📊 CSV Format

Your input CSV should include:

| Column | Description | Required |
|--------|-------------|----------|
| provider_id | Unique identifier | Yes |
| name | Provider full name | Yes |
| address | Practice address | Yes |
| phone | Contact phone | Yes |
| specialty | Medical specialty | No |
| npi | National Provider Identifier | No |
| license_number | State license number | No |

## 🔧 Configuration

Key environment variables in `.env`:

```env
# Database
DATABASE_URL=postgresql://postgres:password@db.xxx.supabase.co:5432/postgres

# Validation Thresholds
AUTO_APPROVE_THRESHOLD=0.80  # Min confidence for auto-approval
QA_THRESHOLD=0.50            # Min confidence to avoid rejection

# Source Weights (should sum to 1.0)
WEIGHT_NPI=0.60
WEIGHT_OCR=0.25
WEIGHT_CSV=0.15

# Processing
DEMO_MODE=true               # Cache API responses for testing
PARALLEL_WORKERS=5           # Number of concurrent workers
MAX_BATCH_SIZE=200          # Maximum providers per batch
```

## 🧪 Testing

Run the test suite:
```bash
pytest backend/tests/ -v
```

Generate and test with demo data:
```bash
python scripts/seed_demo_data.py
```

## 📁 Project Structure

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
├── scripts/              # Setup and utility scripts
├── docs/                 # Documentation
└── demo_data/           # Sample data
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [CMS NPI Registry](https://npiregistry.cms.hhs.gov/) for provider data validation
- [Supabase](https://supabase.com/) for database hosting
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) for document processing

## 📧 Contact

Project Link: [https://github.com/yourusername/provider-data-validator](https://github.com/yourusername/provider-data-validator)

---

<div align="center">
Made with ❤️ for healthcare data quality
</div>
