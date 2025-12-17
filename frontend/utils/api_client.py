import requests
from typing import Dict, Any, List, Optional, BinaryIO
import os


class APIClient:
    def __init__(self, base_url: str = None):
        if base_url is None:
            base_url = os.environ.get('API_URL', 'http://localhost:8000')
        self.base_url = base_url.rstrip('/')
    
    def _get(self, endpoint: str, params: Dict = None) -> Dict[str, Any]:
        try:
            response = requests.get(
                f"{self.base_url}{endpoint}",
                params=params,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def _post(self, endpoint: str, data: Dict = None, json_data: Dict = None) -> Dict[str, Any]:
        try:
            response = requests.post(
                f"{self.base_url}{endpoint}",
                data=data,
                json=json_data,
                timeout=60
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def _post_files(self, endpoint: str, files: Dict, data: Dict = None) -> Dict[str, Any]:
        try:
            response = requests.post(
                f"{self.base_url}{endpoint}",
                files=files,
                data=data,
                timeout=120
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def _put(self, endpoint: str, json_data: Dict = None) -> Dict[str, Any]:
        try:
            response = requests.put(
                f"{self.base_url}{endpoint}",
                json=json_data,
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def _get_bytes(self, endpoint: str, params: Dict = None) -> bytes:
        try:
            response = requests.get(
                f"{self.base_url}{endpoint}",
                params=params,
                timeout=60
            )
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            return b""
    
    def health_check(self) -> Dict[str, Any]:
        return self._get("/api/health")
    
    def create_job(self, csv_file, pdf_files: List = None, job_name: str = "") -> Dict[str, Any]:
        files = {"csv_file": (csv_file.name, csv_file, "text/csv")}
        
        if pdf_files:
            for i, pdf in enumerate(pdf_files):
                files[f"pdf_files"] = (pdf.name, pdf, "application/pdf")
        
        data = {"job_name": job_name}
        
        return self._post_files("/api/jobs/create", files=files, data=data)
    
    def start_job(self, job_id: str) -> Dict[str, Any]:
        return self._post(f"/api/jobs/{job_id}/start")
    
    def get_job_status(self, job_id: str) -> Dict[str, Any]:
        return self._get(f"/api/jobs/{job_id}/status")
    
    def get_job_providers(
        self,
        job_id: str,
        limit: int = 50,
        offset: int = 0,
        status: str = None
    ) -> Dict[str, Any]:
        params = {"limit": limit, "offset": offset}
        if status:
            params["status"] = status
        return self._get(f"/api/jobs/{job_id}/providers", params=params)
    
    def get_provider(self, provider_id: str) -> Dict[str, Any]:
        return self._get(f"/api/providers/{provider_id}")
    
    def get_qa_queue(self, job_id: str) -> Dict[str, Any]:
        return self._get(f"/api/jobs/{job_id}/qa-queue")
    
    def approve_provider(self, provider_id: str, approved_values: Dict[str, str]) -> Dict[str, Any]:
        return self._put(
            f"/api/providers/{provider_id}/approve",
            json_data={"approved_values": approved_values}
        )
    
    def export_job(self, job_id: str, format: str = "csv") -> bytes:
        return self._get_bytes(f"/api/jobs/{job_id}/export", params={"format": format})


def get_api_client() -> APIClient:
    api_url = os.environ.get('API_URL', 'http://localhost:8000')
    return APIClient(api_url)
