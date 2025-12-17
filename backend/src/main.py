import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.src.config import settings
from backend.src.api.routes import router
from backend.src.services.file_service import file_service

app = FastAPI(
    title="Provider Data Validation API",
    description="AI-powered healthcare provider data validation system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.on_event("startup")
async def startup_event():
    file_service.ensure_directories()
    
    from backend.src.database import db
    if db.test_connection():
        print("Database connection successful")
    else:
        print("Warning: Database connection failed")


@app.get("/")
async def root():
    return {
        "name": "Provider Data Validation API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }
