import httpx
import json
import os
import asyncio
from typing import Dict, Any, Optional
from datetime import datetime

from backend.src.config import settings


class NPIService:
    def __init__(self):
        self.base_url = settings.NPI_API_URL
        self.cache_dir = settings.CACHE_DIR
        self.demo_mode = settings.DEMO_MODE
        self.max_retries = 3
        self.timeout = 30.0
    
    def _get_cache_path(self, npi: str) -> str:
        return os.path.join(self.cache_dir, f"npi_{npi}.json")
    
    def _load_from_cache(self, npi: str) -> Optional[Dict[str, Any]]:
        cache_path = self._get_cache_path(npi)
        if os.path.exists(cache_path):
            try:
                with open(cache_path, 'r') as f:
                    return json.load(f)
            except Exception:
                return None
        return None
    
    def _save_to_cache(self, npi: str, data: Dict[str, Any]) -> None:
        try:
            os.makedirs(self.cache_dir, exist_ok=True)
            cache_path = self._get_cache_path(npi)
            with open(cache_path, 'w') as f:
                json.dump(data, f)
        except Exception:
            pass
    
    async def lookup_npi(self, npi: str) -> Optional[Dict[str, Any]]:
        if not npi or len(npi) != 10:
            return None
        
        if self.demo_mode:
            cached = self._load_from_cache(npi)
            if cached:
                return cached
        
        for attempt in range(self.max_retries):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    response = await client.get(
                        self.base_url,
                        params={"number": npi}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        normalized = self._normalize_response(data)
                        
                        if self.demo_mode and normalized:
                            self._save_to_cache(npi, normalized)
                        
                        return normalized
                    
            except httpx.TimeoutException:
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(1 * (attempt + 1))
                continue
            except Exception as e:
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(1 * (attempt + 1))
                continue
        
        return None
    
    def _normalize_response(self, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        try:
            results = data.get('results', [])
            if not results:
                return None
            
            result = results[0]
            basic = result.get('basic', {})
            addresses = result.get('addresses', [])
            taxonomies = result.get('taxonomies', [])
            
            practice_address = None
            mailing_address = None
            for addr in addresses:
                if addr.get('address_purpose') == 'LOCATION':
                    practice_address = addr
                elif addr.get('address_purpose') == 'MAILING':
                    mailing_address = addr
            
            address = practice_address or mailing_address or {}
            
            primary_taxonomy = None
            for tax in taxonomies:
                if tax.get('primary'):
                    primary_taxonomy = tax
                    break
            if not primary_taxonomy and taxonomies:
                primary_taxonomy = taxonomies[0]
            
            entity_type = result.get('enumeration_type', '')
            if entity_type == 'NPI-1':
                name = f"{basic.get('first_name', '')} {basic.get('last_name', '')}".strip()
                if basic.get('middle_name'):
                    name = f"{basic.get('first_name', '')} {basic.get('middle_name', '')} {basic.get('last_name', '')}".strip()
            else:
                name = basic.get('organization_name', '')
            
            full_address = ""
            if address:
                parts = [
                    address.get('address_1', ''),
                    address.get('address_2', ''),
                    address.get('city', ''),
                    address.get('state', ''),
                    address.get('postal_code', '')[:5] if address.get('postal_code') else ''
                ]
                full_address = ', '.join(p for p in parts if p)
            
            phone = address.get('telephone_number', '')
            
            specialty = primary_taxonomy.get('desc', '') if primary_taxonomy else ''
            license_number = primary_taxonomy.get('license', '') if primary_taxonomy else ''
            
            return {
                'npi': result.get('number', ''),
                'name': name,
                'address': full_address,
                'phone': phone,
                'specialty': specialty,
                'license_number': license_number,
                'entity_type': entity_type,
                'status': basic.get('status', ''),
                'enumeration_date': basic.get('enumeration_date', ''),
                'last_updated': basic.get('last_updated', ''),
                'raw_data': result
            }
            
        except Exception as e:
            return None
    
    async def verify_npi_exists(self, npi: str) -> bool:
        result = await self.lookup_npi(npi)
        return result is not None
    
    async def check_api_health(self) -> bool:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(
                    self.base_url,
                    params={"number": "1234567893"}
                )
                return response.status_code == 200
        except Exception:
            return False


npi_service = NPIService()
