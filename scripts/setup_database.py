#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.src.database import db


SCHEMA_SQL = """
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS jobs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    job_name TEXT NOT NULL,
    status TEXT DEFAULT 'pending',
    total_count INTEGER DEFAULT 0,
    processed_count INTEGER DEFAULT 0,
    auto_approved_count INTEGER DEFAULT 0,
    qa_required_count INTEGER DEFAULT 0,
    rejected_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS providers (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    provider_id TEXT NOT NULL,
    name TEXT,
    address TEXT,
    phone TEXT,
    specialty TEXT,
    npi TEXT,
    license_number TEXT,
    status TEXT DEFAULT 'pending',
    job_id UUID REFERENCES jobs(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS validation_fields (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    provider_id UUID REFERENCES providers(id) ON DELETE CASCADE,
    field_name TEXT NOT NULL,
    original_value TEXT,
    candidate_value TEXT,
    confidence_score DECIMAL(5,4) DEFAULT 0,
    sources_used JSONB DEFAULT '[]',
    decision TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    provider_id UUID REFERENCES providers(id) ON DELETE CASCADE,
    file_name TEXT,
    file_path TEXT,
    file_type TEXT,
    ocr_text TEXT,
    ocr_confidence DECIMAL(5,4) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_providers_job_id ON providers(job_id);
CREATE INDEX IF NOT EXISTS idx_providers_status ON providers(status);
CREATE INDEX IF NOT EXISTS idx_providers_npi ON providers(npi);
CREATE INDEX IF NOT EXISTS idx_validation_fields_provider_id ON validation_fields(provider_id);
CREATE INDEX IF NOT EXISTS idx_validation_fields_decision ON validation_fields(decision);
CREATE INDEX IF NOT EXISTS idx_documents_provider_id ON documents(provider_id);
"""


def setup_database():
    print("Setting up database schema...")
    
    if not db.test_connection():
        print("ERROR: Could not connect to database")
        print("Make sure DATABASE_URL environment variable is set")
        return False
    
    print("Database connection successful")
    
    try:
        statements = [s.strip() for s in SCHEMA_SQL.split(';') if s.strip()]
        
        for statement in statements:
            if statement:
                db.execute(statement + ';')
                print(f"Executed: {statement[:50]}...")
        
        print("\nDatabase schema created successfully!")
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to create schema: {str(e)}")
        return False


if __name__ == "__main__":
    success = setup_database()
    sys.exit(0 if success else 1)
