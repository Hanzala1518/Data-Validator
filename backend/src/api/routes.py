import os
from typing import List, Optional
from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, HTTPException, Query
from fastapi.responses import StreamingResponse
import io

from backend.src.database import (
    create_job, get_job, update_job,
    get_providers_by_job, get_provider,
    get_validation_fields, get_documents,
    update_provider, update_validation_field,
    get_qa_queue
)
from backend.src.services.file_service import file_service
from backend.src.services.orchestrator import orchestrator
from backend.src.services.npi_service import npi_service
from backend.src.models.job import JobCreateResponse, JobStatusResponse, JobProgress, JobMetrics
from backend.src.models.provider import ProviderApproval

router = APIRouter()


@router.get("/health")
async def health_check():
    from backend.src.database import db
    
    db_status = db.test_connection()
    npi_status = await npi_service.check_api_health()
    
    return {
        "status": "healthy" if db_status else "degraded",
        "database": "connected" if db_status else "disconnected",
        "npi_api": "available" if npi_status else "unavailable"
    }


@router.post("/jobs/create", response_model=JobCreateResponse)
async def create_validation_job(
    csv_file: UploadFile = File(...),
    pdf_files: List[UploadFile] = File(default=[]),
    job_name: str = Form(...)
):
    csv_content = await csv_file.read()
    validation = file_service.validate_file(csv_file.filename, csv_content, 'csv')
    if not validation['valid']:
        raise HTTPException(status_code=400, detail=validation['error'])
    
    job = create_job(job_name)
    job_id = job['id']
    
    csv_path = file_service.save_upload(csv_file.filename, csv_content, job_id)
    
    pdf_paths = []
    for pdf_file in pdf_files:
        pdf_content = await pdf_file.read()
        validation = file_service.validate_file(pdf_file.filename, pdf_content, 'pdf')
        if validation['valid']:
            pdf_path = file_service.save_upload(pdf_file.filename, pdf_content, job_id)
            pdf_paths.append(pdf_path)
    
    providers_data = file_service.parse_csv(csv_path)
    update_job(job_id, {'total_count': len(providers_data)})
    
    return JobCreateResponse(
        job_id=job_id,
        message=f"Job created with {len(providers_data)} providers and {len(pdf_paths)} PDF files"
    )


@router.post("/jobs/{job_id}/start")
async def start_job(job_id: str, background_tasks: BackgroundTasks):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if job['status'] not in ['pending', 'failed']:
        raise HTTPException(status_code=400, detail=f"Job already {job['status']}")
    
    pdf_paths = file_service.get_job_pdfs(job_id)
    
    from backend.src.services.file_service import file_service as fs
    job_upload_dir = os.path.join(fs.upload_dir, job_id)
    csv_path = None
    if os.path.exists(job_upload_dir):
        for filename in os.listdir(job_upload_dir):
            if filename.endswith('.csv'):
                csv_path = os.path.join(job_upload_dir, filename)
                break
    
    if csv_path:
        providers_data = file_service.parse_csv(csv_path)
        
        from backend.src.database import create_provider
        created_providers = []
        for provider_data in providers_data:
            provider_data['job_id'] = job_id
            provider = create_provider(provider_data)
            created_providers.append(provider)
        
        pdf_map = {}
        provider_ids = [p['provider_id'] for p in created_providers]
        for pdf_path in pdf_paths:
            filename = os.path.basename(pdf_path)
            matched_id = file_service.match_pdf_to_provider(filename, provider_ids)
            if matched_id:
                pdf_map[matched_id] = pdf_path
    else:
        pdf_map = {}
    
    # Add the async task directly - BackgroundTasks handles async functions properly
    background_tasks.add_task(orchestrator.process_batch, job_id, pdf_map)
    
    return {"status": "accepted", "message": "Job processing started"}


@router.get("/jobs/{job_id}/status", response_model=JobStatusResponse)
async def get_job_status(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    total = job.get('total_count', 0)
    processed = job.get('processed_count', 0)
    percentage = (processed / total * 100) if total > 0 else 0
    
    return JobStatusResponse(
        id=job['id'],
        job_name=job['job_name'],
        status=job['status'],
        progress=JobProgress(
            total=total,
            processed=processed,
            percentage=round(percentage, 1)
        ),
        metrics=JobMetrics(
            auto_approved=job.get('auto_approved_count', 0),
            qa_required=job.get('qa_required_count', 0),
            rejected=job.get('rejected_count', 0)
        )
    )


@router.get("/jobs/{job_id}/providers")
async def get_job_providers(
    job_id: str,
    limit: int = Query(default=50, le=200),
    offset: int = Query(default=0, ge=0),
    status: Optional[str] = Query(default=None)
):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    providers = get_providers_by_job(job_id, limit=limit, offset=offset, status=status)
    
    result = []
    for provider in providers:
        validation_fields = get_validation_fields(provider['id'])
        result.append({
            **provider,
            'validation_fields': validation_fields
        })
    
    return {
        "providers": result,
        "total": job.get('total_count', 0),
        "limit": limit,
        "offset": offset
    }


@router.get("/providers/{provider_id}")
async def get_provider_details(provider_id: str):
    provider = get_provider(provider_id)
    if not provider:
        raise HTTPException(status_code=404, detail="Provider not found")
    
    validation_fields = get_validation_fields(provider_id)
    documents = get_documents(provider_id)
    
    return {
        **provider,
        'validation_fields': validation_fields,
        'documents': documents
    }


@router.get("/jobs/{job_id}/qa-queue")
async def get_qa_queue_items(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    qa_items = get_qa_queue(job_id)
    
    result = []
    for item in qa_items:
        validation_fields = item.get('validation_fields', [])
        if validation_fields and validation_fields[0]:
            fields_needing_review = [
                f for f in validation_fields 
                if isinstance(f, dict) and f.get('decision') == 'qa_required'
            ]
        else:
            fields_needing_review = []
        
        result.append({
            'provider': {k: v for k, v in item.items() if k != 'validation_fields'},
            'fields_needing_review': fields_needing_review
        })
    
    return {"qa_items": result, "count": len(result)}


@router.put("/providers/{provider_id}/approve")
async def approve_provider(provider_id: str, approval: ProviderApproval):
    provider = get_provider(provider_id)
    if not provider:
        raise HTTPException(status_code=404, detail="Provider not found")
    
    validation_fields = get_validation_fields(provider_id)
    
    for field in validation_fields:
        field_name = field['field_name']
        if field_name in approval.approved_values:
            update_validation_field(field['id'], {
                'candidate_value': approval.approved_values[field_name],
                'decision': 'approved'
            })
    
    update_provider(provider_id, {'status': 'validated'})
    
    return {"status": "success", "message": "Provider approved"}


@router.get("/jobs/{job_id}/export")
async def export_job(job_id: str, format: str = Query(default="csv")):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    result = await orchestrator.generate_export(job_id, format)
    
    if not result['success']:
        raise HTTPException(status_code=500, detail=result.get('error', 'Export failed'))
    
    content = result['content']
    filename = result['filename']
    content_type = result['content_type']
    
    return StreamingResponse(
        io.BytesIO(content),
        media_type=content_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
