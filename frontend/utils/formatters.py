from typing import Any, Dict
from datetime import datetime


def format_percentage(value: float) -> str:
    return f"{value:.1f}%"


def format_confidence(value: float) -> str:
    return f"{value:.0%}"


def format_datetime(value: Any) -> str:
    if value is None:
        return "N/A"
    if isinstance(value, str):
        try:
            dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
            return dt.strftime("%Y-%m-%d %H:%M")
        except:
            return value
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M")
    return str(value)


def format_status(status: str) -> str:
    status_map = {
        'pending': 'Pending',
        'processing': 'Processing',
        'validated': 'Validated',
        'qa_required': 'QA Required',
        'rejected': 'Rejected',
        'completed': 'Completed',
        'failed': 'Failed'
    }
    return status_map.get(status, status.title())


def get_status_color(status: str) -> str:
    color_map = {
        'pending': 'gray',
        'processing': 'blue',
        'validated': 'green',
        'auto_approved': 'green',
        'qa_required': 'orange',
        'rejected': 'red',
        'completed': 'green',
        'failed': 'red',
        'approved': 'green'
    }
    return color_map.get(status, 'gray')


def truncate_text(text: str, max_length: int = 50) -> str:
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."
