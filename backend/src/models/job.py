from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class JobStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class JobCreate(BaseModel):
    job_name: str = Field(..., description="Name for this validation job")


class JobInDB(BaseModel):
    id: str
    job_name: str
    status: JobStatus = JobStatus.PENDING
    total_count: int = 0
    processed_count: int = 0
    auto_approved_count: int = 0
    qa_required_count: int = 0
    rejected_count: int = 0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class JobProgress(BaseModel):
    total: int
    processed: int
    percentage: float


class JobMetrics(BaseModel):
    auto_approved: int
    qa_required: int
    rejected: int


class JobStatusResponse(BaseModel):
    id: str
    job_name: str
    status: JobStatus
    progress: JobProgress
    metrics: JobMetrics


class JobCreateResponse(BaseModel):
    job_id: str
    message: str
