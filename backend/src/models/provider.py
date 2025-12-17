from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class ProviderStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    VALIDATED = "validated"
    QA_REQUIRED = "qa_required"
    REJECTED = "rejected"


class ProviderCreate(BaseModel):
    provider_id: str = Field(..., description="Unique provider identifier")
    name: str = Field(..., description="Provider full name")
    address: Optional[str] = Field(default="", description="Provider address")
    phone: Optional[str] = Field(default="", description="Provider phone number")
    specialty: Optional[str] = Field(default="", description="Medical specialty")
    npi: Optional[str] = Field(default="", description="National Provider Identifier")
    license_number: Optional[str] = Field(default="", description="State license number")
    job_id: Optional[str] = Field(default=None, description="Associated job ID")


class ProviderInDB(BaseModel):
    id: str
    provider_id: str
    name: str
    address: Optional[str] = ""
    phone: Optional[str] = ""
    specialty: Optional[str] = ""
    npi: Optional[str] = ""
    license_number: Optional[str] = ""
    status: ProviderStatus = ProviderStatus.PENDING
    job_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProviderWithValidation(ProviderInDB):
    validation_fields: List[Dict[str, Any]] = []
    documents: List[Dict[str, Any]] = []


class ProviderApproval(BaseModel):
    approved_values: Dict[str, str] = Field(
        ..., 
        description="Field name to approved value mapping"
    )
