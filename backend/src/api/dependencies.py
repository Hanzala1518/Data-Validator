from backend.src.database import db


def get_db():
    return db


def validate_job_id(job_id: str) -> bool:
    if not job_id:
        return False
    try:
        parts = job_id.split('-')
        return len(parts) == 5
    except:
        return False
