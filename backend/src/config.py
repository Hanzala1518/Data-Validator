import os
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List
import json


class Settings(BaseSettings):
    DATABASE_URL: str = Field(default="")
    PGHOST: str = Field(default="localhost")
    PGPORT: str = Field(default="5432")
    PGUSER: str = Field(default="postgres")
    PGPASSWORD: str = Field(default="")
    PGDATABASE: str = Field(default="postgres")
    
    NPI_API_URL: str = Field(default="https://npiregistry.cms.hhs.gov/api/?version=2.1")
    
    AUTO_APPROVE_THRESHOLD: float = Field(default=0.80)
    QA_THRESHOLD: float = Field(default=0.50)
    
    WEIGHT_NPI: float = Field(default=0.60)
    WEIGHT_OCR: float = Field(default=0.25)
    WEIGHT_CSV: float = Field(default=0.15)
    
    DEMO_MODE: bool = Field(default=True)
    
    CORS_ORIGINS: str = Field(default='["*"]')
    
    UPLOAD_DIR: str = Field(default="backend/data/uploads")
    PROCESSED_DIR: str = Field(default="backend/data/processed")
    CACHE_DIR: str = Field(default="backend/data/cache")
    
    MAX_FILE_SIZE_MB: int = Field(default=10)
    MAX_BATCH_SIZE: int = Field(default=200)
    PARALLEL_WORKERS: int = Field(default=5)
    
    class Config:
        env_file = ".env"
        extra = "allow"
    
    def get_cors_origins(self) -> List[str]:
        try:
            return json.loads(self.CORS_ORIGINS)
        except:
            return ["*"]


settings = Settings()
