from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class ValidationDecision(str, Enum):
    PENDING = "pending"
    AUTO_APPROVED = "auto_approved"
    QA_REQUIRED = "qa_required"
    APPROVED = "approved"
    REJECTED = "rejected"


class ValidationFieldCreate(BaseModel):
    provider_id: str
    field_name: str
    original_value: str = ""
    candidate_value: str = ""
    confidence_score: float = Field(default=0.0, ge=0.0, le=1.0)
    sources_used: List[str] = []
    decision: ValidationDecision = ValidationDecision.PENDING


class ValidationFieldInDB(BaseModel):
    id: str
    provider_id: str
    field_name: str
    original_value: str = ""
    candidate_value: str = ""
    confidence_score: float = 0.0
    sources_used: Any = []
    decision: str = "pending"
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ValidationResult(BaseModel):
    field_name: str
    candidate_value: str
    confidence_score: float
    source: str
    match_details: Optional[Dict[str, Any]] = None


class AggregatedValidation(BaseModel):
    field_name: str
    original_value: str
    candidates: List[ValidationResult]
    final_confidence: float
    final_value: str
    decision: ValidationDecision
