# Provider Data Validation API Documentation

## Base URL
```
http://localhost:8000/api
```

## Endpoints

### Health Check
```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "npi_api": "available"
}
```

---

### Create Validation Job
```
POST /api/jobs/create
```

**Content-Type:** `multipart/form-data`

**Parameters:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| csv_file | File | Yes | CSV file with provider data |
| pdf_files | File[] | No | PDF documents for OCR validation |
| job_name | String | Yes | Name for the validation job |

**Response:**
```json
{
  "job_id": "uuid-string",
  "message": "Job created with 50 providers and 5 PDF files"
}
```

---

### Start Job Processing
```
POST /api/jobs/{job_id}/start
```

**Response:**
```json
{
  "status": "accepted",
  "message": "Job processing started"
}
```

---

### Get Job Status
```
GET /api/jobs/{job_id}/status
```

**Response:**
```json
{
  "id": "uuid-string",
  "job_name": "Q4 Provider Update",
  "status": "processing",
  "progress": {
    "total": 50,
    "processed": 25,
    "percentage": 50.0
  },
  "metrics": {
    "auto_approved": 15,
    "qa_required": 8,
    "rejected": 2
  }
}
```

---

### Get Job Providers
```
GET /api/jobs/{job_id}/providers
```

**Query Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| limit | int | 50 | Max providers to return (max 200) |
| offset | int | 0 | Pagination offset |
| status | string | null | Filter by status |

**Response:**
```json
{
  "providers": [
    {
      "id": "uuid-string",
      "provider_id": "P00001",
      "name": "Dr. John Smith",
      "npi": "1234567893",
      "status": "validated",
      "validation_fields": [...]
    }
  ],
  "total": 50,
  "limit": 50,
  "offset": 0
}
```

---

### Get Provider Details
```
GET /api/providers/{provider_id}
```

**Response:**
```json
{
  "id": "uuid-string",
  "provider_id": "P00001",
  "name": "Dr. John Smith",
  "address": "123 Main St, City, ST 12345",
  "phone": "(555) 123-4567",
  "specialty": "Family Medicine",
  "npi": "1234567893",
  "license_number": "MD12345678",
  "status": "validated",
  "validation_fields": [...],
  "documents": [...]
}
```

---

### Get QA Queue
```
GET /api/jobs/{job_id}/qa-queue
```

**Response:**
```json
{
  "qa_items": [
    {
      "provider": {...},
      "fields_needing_review": [
        {
          "field_name": "address",
          "original_value": "123 Main St",
          "candidate_value": "123 Main Street",
          "confidence_score": 0.65,
          "decision": "qa_required"
        }
      ]
    }
  ],
  "count": 5
}
```

---

### Approve Provider
```
PUT /api/providers/{provider_id}/approve
```

**Request Body:**
```json
{
  "approved_values": {
    "name": "Dr. John Smith",
    "address": "123 Main Street, City, ST 12345"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Provider approved"
}
```

---

### Export Job Data
```
GET /api/jobs/{job_id}/export
```

**Query Parameters:**
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| format | string | csv | Export format (csv or pdf) |

**Response:** Binary file download

---

## Status Values

### Job Status
- `pending` - Job created, not started
- `processing` - Job is being processed
- `completed` - Job finished successfully
- `failed` - Job encountered an error

### Provider Status
- `pending` - Not yet processed
- `processing` - Currently being validated
- `validated` - Auto-approved or manually approved
- `qa_required` - Needs human review
- `rejected` - Failed validation

### Validation Decision
- `auto_approved` - Confidence >= 80%
- `qa_required` - Confidence 50-80%
- `rejected` - Confidence < 50%
- `approved` - Manually approved by user
