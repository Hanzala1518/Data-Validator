import os
import shutil
import csv
import io
from typing import Dict, Any, List, Optional, BinaryIO
from datetime import datetime
import pandas as pd

from backend.src.config import settings


class FileService:
    def __init__(self):
        self.upload_dir = settings.UPLOAD_DIR
        self.processed_dir = settings.PROCESSED_DIR
        self.max_file_size = settings.MAX_FILE_SIZE_MB * 1024 * 1024
        self.allowed_csv_types = ['.csv']
        self.allowed_pdf_types = ['.pdf']
        self.allowed_image_types = ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']
    
    def ensure_directories(self) -> None:
        for directory in [self.upload_dir, self.processed_dir, settings.CACHE_DIR]:
            os.makedirs(directory, exist_ok=True)
    
    def validate_file(self, filename: str, content: bytes, file_type: str = 'csv') -> Dict[str, Any]:
        if len(content) > self.max_file_size:
            return {
                'valid': False,
                'error': f'File size exceeds {settings.MAX_FILE_SIZE_MB}MB limit'
            }
        
        ext = os.path.splitext(filename)[1].lower()
        
        if file_type == 'csv':
            if ext not in self.allowed_csv_types:
                return {
                    'valid': False,
                    'error': f'Invalid file type. Expected CSV, got {ext}'
                }
        elif file_type == 'pdf':
            if ext not in self.allowed_pdf_types + self.allowed_image_types:
                return {
                    'valid': False,
                    'error': f'Invalid file type. Expected PDF or image, got {ext}'
                }
        
        return {'valid': True}
    
    def save_upload(self, filename: str, content: bytes, job_id: str) -> str:
        self.ensure_directories()
        
        job_upload_dir = os.path.join(self.upload_dir, job_id)
        os.makedirs(job_upload_dir, exist_ok=True)
        
        safe_filename = self._sanitize_filename(filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{safe_filename}"
        
        file_path = os.path.join(job_upload_dir, unique_filename)
        
        with open(file_path, 'wb') as f:
            f.write(content)
        
        return file_path
    
    def _sanitize_filename(self, filename: str) -> str:
        safe_chars = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-')
        sanitized = ''.join(c if c in safe_chars else '_' for c in filename)
        return sanitized[:255]
    
    def parse_csv(self, file_path: str) -> List[Dict[str, Any]]:
        try:
            df = pd.read_csv(file_path)
            
            column_mapping = {
                'provider_id': ['provider_id', 'id', 'provider id', 'providerid'],
                'name': ['name', 'provider_name', 'provider name', 'full_name', 'fullname'],
                'address': ['address', 'full_address', 'street_address', 'practice_address'],
                'phone': ['phone', 'telephone', 'phone_number', 'contact_phone'],
                'specialty': ['specialty', 'specialization', 'medical_specialty'],
                'npi': ['npi', 'npi_number', 'national_provider_identifier'],
                'license_number': ['license', 'license_number', 'license_no', 'medical_license'],
            }
            
            df.columns = df.columns.str.lower().str.strip()
            
            rename_map = {}
            for standard_name, variants in column_mapping.items():
                for variant in variants:
                    if variant in df.columns:
                        rename_map[variant] = standard_name
                        break
            
            df = df.rename(columns=rename_map)
            
            providers = []
            for idx, row in df.iterrows():
                provider = {
                    'provider_id': str(row.get('provider_id', f'P{idx+1:05d}')),
                    'name': str(row.get('name', '')).strip() if pd.notna(row.get('name')) else '',
                    'address': str(row.get('address', '')).strip() if pd.notna(row.get('address')) else '',
                    'phone': str(row.get('phone', '')).strip() if pd.notna(row.get('phone')) else '',
                    'specialty': str(row.get('specialty', '')).strip() if pd.notna(row.get('specialty')) else '',
                    'npi': str(row.get('npi', '')).strip() if pd.notna(row.get('npi')) else '',
                    'license_number': str(row.get('license_number', '')).strip() if pd.notna(row.get('license_number')) else '',
                }
                providers.append(provider)
            
            return providers
            
        except Exception as e:
            raise ValueError(f"Failed to parse CSV: {str(e)}")
    
    def parse_csv_content(self, content: bytes) -> List[Dict[str, Any]]:
        try:
            df = pd.read_csv(io.BytesIO(content))
            
            column_mapping = {
                'provider_id': ['provider_id', 'id', 'provider id', 'providerid'],
                'name': ['name', 'provider_name', 'provider name', 'full_name', 'fullname'],
                'address': ['address', 'full_address', 'street_address', 'practice_address'],
                'phone': ['phone', 'telephone', 'phone_number', 'contact_phone'],
                'specialty': ['specialty', 'specialization', 'medical_specialty'],
                'npi': ['npi', 'npi_number', 'national_provider_identifier'],
                'license_number': ['license', 'license_number', 'license_no', 'medical_license'],
            }
            
            df.columns = df.columns.str.lower().str.strip()
            
            rename_map = {}
            for standard_name, variants in column_mapping.items():
                for variant in variants:
                    if variant in df.columns:
                        rename_map[variant] = standard_name
                        break
            
            df = df.rename(columns=rename_map)
            
            providers = []
            for idx, row in df.iterrows():
                provider = {
                    'provider_id': str(row.get('provider_id', f'P{idx+1:05d}')),
                    'name': str(row.get('name', '')).strip() if pd.notna(row.get('name')) else '',
                    'address': str(row.get('address', '')).strip() if pd.notna(row.get('address')) else '',
                    'phone': str(row.get('phone', '')).strip() if pd.notna(row.get('phone')) else '',
                    'specialty': str(row.get('specialty', '')).strip() if pd.notna(row.get('specialty')) else '',
                    'npi': str(row.get('npi', '')).strip() if pd.notna(row.get('npi')) else '',
                    'license_number': str(row.get('license_number', '')).strip() if pd.notna(row.get('license_number')) else '',
                }
                providers.append(provider)
            
            return providers
            
        except Exception as e:
            raise ValueError(f"Failed to parse CSV: {str(e)}")
    
    def match_pdf_to_provider(self, pdf_filename: str, provider_ids: List[str]) -> Optional[str]:
        base_name = os.path.splitext(pdf_filename)[0].lower()
        
        for provider_id in provider_ids:
            if provider_id.lower() in base_name:
                return provider_id
        
        return None
    
    def get_job_pdfs(self, job_id: str) -> List[str]:
        job_dir = os.path.join(self.upload_dir, job_id)
        if not os.path.exists(job_dir):
            return []
        
        pdfs = []
        for filename in os.listdir(job_dir):
            ext = os.path.splitext(filename)[1].lower()
            if ext in self.allowed_pdf_types + self.allowed_image_types:
                pdfs.append(os.path.join(job_dir, filename))
        
        return pdfs
    
    def cleanup_job_files(self, job_id: str) -> None:
        job_upload_dir = os.path.join(self.upload_dir, job_id)
        if os.path.exists(job_upload_dir):
            shutil.rmtree(job_upload_dir)


file_service = FileService()
