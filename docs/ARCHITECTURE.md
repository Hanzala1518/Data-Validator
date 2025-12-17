# System Architecture

## Overview

The Provider Data Validation System uses an agent-based architecture to validate healthcare provider data from multiple sources.

```
                                    ┌─────────────────┐
                                    │   Streamlit     │
                                    │   Frontend      │
                                    │   (Port 5000)   │
                                    └────────┬────────┘
                                             │
                                             ▼
                                    ┌─────────────────┐
                                    │   FastAPI       │
                                    │   Backend       │
                                    │   (Port 8000)   │
                                    └────────┬────────┘
                                             │
                    ┌────────────────────────┼────────────────────────┐
                    │                        │                        │
                    ▼                        ▼                        ▼
           ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
           │  Orchestrator   │────▶│   AI Agents     │────▶│   Database      │
           │   Service       │     │   (4 types)     │     │   (PostgreSQL)  │
           └─────────────────┘     └─────────────────┘     └─────────────────┘
                    │                        │
                    ▼                        ▼
           ┌─────────────────┐     ┌─────────────────┐
           │  File Service   │     │  NPI Registry   │
           │  (CSV, PDF)     │     │  API (External) │
           └─────────────────┘     └─────────────────┘
```

---

## Agent Architecture

### BaseAgent (Abstract)
- Logging capabilities
- Standard process() interface
- Error handling

### ValidationAgent
- NPI Registry API integration
- Fuzzy matching (name, address, phone)
- Confidence scoring per field

### OCRAgent
- PDF to image conversion
- Tesseract OCR processing
- Field extraction via regex

### QAAgent
- Source aggregation
- Weighted confidence calculation
- Decision making (approve/QA/reject)

### DirectoryAgent
- Export generation (CSV, PDF)
- Report formatting
- Email draft generation

---

## Data Flow

```
1. UPLOAD
   CSV File ──────────────────────────────▶ File Service
   PDF Files ─────────────────────────────▶ File Service
                                                  │
2. CREATE JOB                                     ▼
   Job Record ◀────────────────────────── Database
   Provider Records ◀───────────────────── Database
                                                  │
3. PROCESS (Parallel with Semaphore)              ▼
   ┌──────────────────────────────────────────────┐
   │  For each Provider:                          │
   │                                              │
   │  ┌─────────────┐    ┌─────────────┐         │
   │  │ Validation  │    │    OCR      │         │
   │  │   Agent     │    │   Agent     │         │
   │  └──────┬──────┘    └──────┬──────┘         │
   │         │                  │                 │
   │         └────────┬─────────┘                 │
   │                  ▼                           │
   │         ┌─────────────┐                      │
   │         │   QA Agent  │                      │
   │         └──────┬──────┘                      │
   │                │                             │
   │                ▼                             │
   │         Update Provider Status               │
   │         Store Validation Fields              │
   └──────────────────────────────────────────────┘
                         │
4. REVIEW                ▼
   QA Queue ◀──────── Providers with QA status
   Human Review ─────▶ Approve/Modify
                         │
5. EXPORT                ▼
   Directory Agent ──▶ CSV / PDF Reports
```

---

## Confidence Scoring

### Source Weights
| Source | Weight |
|--------|--------|
| NPI Registry | 60% |
| OCR Extraction | 25% |
| CSV Input | 15% |

### Decision Thresholds
| Confidence | Decision |
|------------|----------|
| >= 80% | Auto-Approve |
| 50-80% | QA Required |
| < 50% | Reject |

### Field Matching
- **Name**: Fuzzy match (token sort ratio) >= 85%
- **Address**: Partial match >= 80%
- **Phone**: Exact match after normalization

---

## Database Schema

```sql
jobs
├── id (UUID, PK)
├── job_name
├── status
├── total_count
├── processed_count
├── auto_approved_count
├── qa_required_count
├── rejected_count
└── timestamps

providers
├── id (UUID, PK)
├── provider_id (TEXT, unique per job)
├── name, address, phone, specialty, npi, license
├── status
├── job_id (FK → jobs)
└── timestamps

validation_fields
├── id (UUID, PK)
├── provider_id (FK → providers)
├── field_name
├── original_value
├── candidate_value
├── confidence_score
├── sources_used (JSONB)
└── decision

documents
├── id (UUID, PK)
├── provider_id (FK → providers)
├── file_name, file_path, file_type
├── ocr_text
└── ocr_confidence
```

---

## Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | FastAPI, Python 3.11 |
| Frontend | Streamlit |
| Database | PostgreSQL |
| AI/ML | RapidFuzz, Tesseract OCR |
| External API | NPI Registry |
| Async | asyncio, httpx |
