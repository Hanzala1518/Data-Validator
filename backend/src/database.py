import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager
from typing import List, Dict, Any, Optional
import uuid
import json
from datetime import datetime

from backend.src.config import settings


class Database:
    def __init__(self):
        # Use DATABASE_URL if available (Supabase), otherwise use individual params
        if settings.DATABASE_URL:
            self.connection_string = settings.DATABASE_URL
        else:
            self.connection_params = {
                "host": settings.PGHOST,
                "port": settings.PGPORT,
                "user": settings.PGUSER,
                "password": settings.PGPASSWORD,
                "database": settings.PGDATABASE,
            }
            self.connection_string = None
    
    @contextmanager
    def get_connection(self):
        # Connect using connection string (Supabase) or individual params
        if self.connection_string:
            conn = psycopg2.connect(self.connection_string)
        else:
            conn = psycopg2.connect(**self.connection_params)
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    @contextmanager
    def get_cursor(self):
        with self.get_connection() as conn:
            cursor = conn.cursor(cursor_factory=RealDictCursor)
            try:
                yield cursor
            finally:
                cursor.close()
    
    def execute(self, query: str, params: tuple = None) -> None:
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
    
    def fetch_one(self, query: str, params: tuple = None) -> Optional[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
            result = cursor.fetchone()
            return dict(result) if result else None
    
    def fetch_all(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
            results = cursor.fetchall()
            return [dict(row) for row in results]
    
    def insert_returning(self, query: str, params: tuple = None) -> Dict[str, Any]:
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
            result = cursor.fetchone()
            return dict(result) if result else {}
    
    def test_connection(self) -> bool:
        try:
            with self.get_cursor() as cursor:
                cursor.execute("SELECT 1")
                return True
        except Exception as e:
            print(f"Database connection failed: {e}")
            return False


db = Database()


def create_job(job_name: str) -> Dict[str, Any]:
    query = """
        INSERT INTO jobs (id, job_name, status, total_count, processed_count, 
                          auto_approved_count, qa_required_count, rejected_count, created_at)
        VALUES (%s, %s, 'pending', 0, 0, 0, 0, 0, %s)
        RETURNING *
    """
    job_id = str(uuid.uuid4())
    return db.insert_returning(query, (job_id, job_name, datetime.utcnow()))


def get_job(job_id: str) -> Optional[Dict[str, Any]]:
    query = "SELECT * FROM jobs WHERE id = %s"
    return db.fetch_one(query, (job_id,))


def update_job(job_id: str, updates: Dict[str, Any]) -> None:
    set_clauses = ", ".join([f"{k} = %s" for k in updates.keys()])
    query = f"UPDATE jobs SET {set_clauses}, updated_at = %s WHERE id = %s"
    params = tuple(updates.values()) + (datetime.utcnow(), job_id)
    db.execute(query, params)


def create_provider(provider_data: Dict[str, Any]) -> Dict[str, Any]:
    query = """
        INSERT INTO providers (id, provider_id, name, address, phone, specialty, 
                               npi, license_number, status, job_id, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'pending', %s, %s)
        RETURNING *
    """
    provider_uuid = str(uuid.uuid4())
    params = (
        provider_uuid,
        provider_data.get("provider_id", ""),
        provider_data.get("name", ""),
        provider_data.get("address", ""),
        provider_data.get("phone", ""),
        provider_data.get("specialty", ""),
        provider_data.get("npi", ""),
        provider_data.get("license_number", ""),
        provider_data.get("job_id"),
        datetime.utcnow()
    )
    return db.insert_returning(query, params)


def get_provider(provider_id: str) -> Optional[Dict[str, Any]]:
    query = "SELECT * FROM providers WHERE id = %s"
    return db.fetch_one(query, (provider_id,))


def get_providers_by_job(job_id: str, limit: int = 50, offset: int = 0, 
                         status: str = None) -> List[Dict[str, Any]]:
    if status:
        query = """
            SELECT * FROM providers 
            WHERE job_id = %s AND status = %s
            ORDER BY created_at DESC
            LIMIT %s OFFSET %s
        """
        return db.fetch_all(query, (job_id, status, limit, offset))
    else:
        query = """
            SELECT * FROM providers 
            WHERE job_id = %s
            ORDER BY created_at DESC
            LIMIT %s OFFSET %s
        """
        return db.fetch_all(query, (job_id, limit, offset))


def update_provider(provider_id: str, updates: Dict[str, Any]) -> None:
    set_clauses = ", ".join([f"{k} = %s" for k in updates.keys()])
    query = f"UPDATE providers SET {set_clauses}, updated_at = %s WHERE id = %s"
    params = tuple(updates.values()) + (datetime.utcnow(), provider_id)
    db.execute(query, params)


def create_validation_field(field_data: Dict[str, Any]) -> Dict[str, Any]:
    query = """
        INSERT INTO validation_fields (id, provider_id, field_name, original_value,
                                       candidate_value, confidence_score, sources_used, 
                                       decision, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING *
    """
    field_id = str(uuid.uuid4())
    params = (
        field_id,
        field_data.get("provider_id"),
        field_data.get("field_name", ""),
        field_data.get("original_value", ""),
        field_data.get("candidate_value", ""),
        field_data.get("confidence_score", 0.0),
        json.dumps(field_data.get("sources_used", [])),
        field_data.get("decision", "pending"),
        datetime.utcnow()
    )
    return db.insert_returning(query, params)


def get_validation_fields(provider_id: str) -> List[Dict[str, Any]]:
    query = "SELECT * FROM validation_fields WHERE provider_id = %s ORDER BY field_name"
    return db.fetch_all(query, (provider_id,))


def update_validation_field(field_id: str, updates: Dict[str, Any]) -> None:
    set_clauses = ", ".join([f"{k} = %s" for k in updates.keys()])
    query = f"UPDATE validation_fields SET {set_clauses} WHERE id = %s"
    params = tuple(updates.values()) + (field_id,)
    db.execute(query, params)


def create_document(doc_data: Dict[str, Any]) -> Dict[str, Any]:
    query = """
        INSERT INTO documents (id, provider_id, file_name, file_path, file_type,
                               ocr_text, ocr_confidence, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING *
    """
    doc_id = str(uuid.uuid4())
    params = (
        doc_id,
        doc_data.get("provider_id"),
        doc_data.get("file_name", ""),
        doc_data.get("file_path", ""),
        doc_data.get("file_type", ""),
        doc_data.get("ocr_text", ""),
        doc_data.get("ocr_confidence", 0.0),
        datetime.utcnow()
    )
    return db.insert_returning(query, params)


def get_documents(provider_id: str) -> List[Dict[str, Any]]:
    query = "SELECT * FROM documents WHERE provider_id = %s"
    return db.fetch_all(query, (provider_id,))


def get_qa_queue(job_id: str) -> List[Dict[str, Any]]:
    query = """
        SELECT p.*, 
               array_agg(row_to_json(vf.*)) as validation_fields
        FROM providers p
        LEFT JOIN validation_fields vf ON p.id = vf.provider_id
        WHERE p.job_id = %s AND p.status = 'qa_required'
        GROUP BY p.id
        ORDER BY p.created_at DESC
    """
    return db.fetch_all(query, (job_id,))
