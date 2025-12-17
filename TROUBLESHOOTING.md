# Troubleshooting Guide - Job Not Processing

## Problem: Job shows 0% and providers stuck in "pending"

### Root Cause
The application requires **two separate steps**:
1. **Create Job** - Uploads files and creates database records
2. **Start Processing** - Actually runs the validation workflow

### ✅ Solution Applied
I've updated the Upload page to automatically start processing after job creation. The button now says **"Create & Start Validation"** and performs both steps automatically.

---

## Quick Test

### 1. Test Backend is Running
Open: http://localhost:8000/docs

Try the `/api/health` endpoint - should return:
```json
{
  "status": "healthy",
  "database": "connected",
  "npi_api": "available"
}
```

### 2. Test Job Creation (Manual API Test)
In the API docs (http://localhost:8000/docs):

1. **POST `/api/jobs/create`** - Upload a CSV file
   - Should return `job_id`

2. **POST `/api/jobs/{job_id}/start`** - Start the job
   - Should return `{"status": "accepted", "message": "Job processing started"}`

3. **GET `/api/jobs/{job_id}/status`** - Check status
   - Should show progress

---

## Common Issues & Fixes

### Issue 1: Background Task Not Running

**Symptom**: Job stays at 0%, providers all "pending"

**Possible Causes**:
1. ❌ Forgot to click "Start Processing" (now fixed - auto-starts)
2. ❌ Background task failed silently
3. ❌ Database connection issue during processing

**Check Backend Logs**:
Look for these in the uvicorn terminal:
```
INFO: Processing provider P001
INFO: Job {job_id} completed: X processed...
```

If you don't see these logs, the background task isn't running.

**Fix**: Check terminal for errors. Common issues:
- Database connection timeout
- NPI API rate limiting
- Missing Tesseract (for PDF processing)

---

### Issue 2: Providers Stay "Pending" Forever

**Symptom**: Job shows status but providers don't update

**Debug Steps**:

1. **Check Backend Logs** (uvicorn terminal):
```powershell
# Look for errors like:
ERROR: Batch processing failed: ...
ERROR: Error processing provider P001: ...
```

2. **Check Database Connection**:
```powershell
# In Python
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe scripts/setup_database.py
```

3. **Test NPI API**:
Open: http://localhost:8000/api/health
Check if `npi_api: "available"`

---

### Issue 3: DEMO_MODE Preventing Real Processing

**Symptom**: Instant completion but incorrect data

**Check**: Your `.env` file
```env
DEMO_MODE=false  # Set to false for real validation
```

**Note**: DEMO_MODE caches NPI API responses for testing

---

### Issue 4: Missing Providers in Database

**Symptom**: Job created but no providers listed

**Debug**:
```sql
-- Check Supabase dashboard or run:
SELECT * FROM providers WHERE job_id = 'your-job-id';
```

**Fix**: Providers are created during "Start Processing", not during "Create Job"

---

## Verification Checklist

After uploading a CSV file:

- [ ] Job ID appears in UI
- [ ] Click "Create & Start Validation" (not just "Create")
- [ ] Check backend logs show "Processing provider..."
- [ ] Dashboard shows increasing percentage
- [ ] Providers status changes from "pending" to "processing"
- [ ] Final status becomes "auto_approved", "qa_required", or "rejected"

---

## Watch the Backend Logs

Keep the uvicorn terminal visible. You should see:

```
INFO:     Orchestrator - Processing provider P001
INFO:     ValidationAgent - Validating NPI 1234567890
INFO:     QA Agent - Provider P001 decision: auto_approved (confidence: 0.85)
INFO:     Orchestrator - Job abc-123 completed: 10 processed, 7 approved, 2 QA, 1 rejected
```

If you don't see these logs after clicking "Start", the background task isn't executing.

---

## Force Restart (If Still Stuck)

1. **Stop both servers** (Ctrl+C in both terminals)

2. **Restart backend**:
```powershell
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe -m uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```

3. **Restart frontend**:
```powershell
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe -m streamlit run frontend/app.py --server.port 5000
```

4. **Try uploading again** with the new "Create & Start Validation" button

---

## Still Not Working?

### Enable Debug Mode

Add to your `.env`:
```env
LOG_LEVEL=DEBUG
```

Restart backend and check logs for detailed info.

### Check Supabase Dashboard

1. Go to your Supabase project
2. Navigate to **Table Editor**
3. Check the `jobs` table - status should change from "pending" → "processing" → "completed"
4. Check the `providers` table - status should update during processing

### Test with Demo Data

```powershell
# Generate clean demo data
C:/Users/hanza/OneDrive/Desktop/Data-Validator/Data-Validator/venv/Scripts/python.exe scripts/seed_demo_data.py

# Upload demo_data/demo_providers.csv through the UI
```

---

## What Should Happen (Normal Flow)

1. **Upload CSV** → Job created, providers inserted into database as "pending"
2. **Click Start** → Job status changes to "processing"
3. **Background Task Runs** → Each provider processed:
   - Status: "pending" → "processing"
   - Validate against NPI API
   - Extract data from PDFs (if provided)
   - Calculate confidence scores
   - Make decision: auto_approve/qa_required/rejected
   - Status: "processing" → final status
4. **Completion** → Job status: "completed", all providers have final status

---

## Summary of Fix

✅ **Updated Upload Page**: Button now automatically starts processing after creating job

✅ **No More Manual Start**: Single button does both create + start

✅ **Better UX**: Clear feedback and auto-redirect to dashboard

**Try uploading a CSV now with the new button!**
