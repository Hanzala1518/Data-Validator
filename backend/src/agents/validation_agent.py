from typing import Dict, Any, Optional
from backend.src.agents.base_agent import BaseAgent
from backend.src.services.npi_service import npi_service
from backend.src.utils.validators import (
    fuzzy_match_name,
    fuzzy_match_address,
    fuzzy_match_phone,
    is_valid_npi
)


class ValidationAgent(BaseAgent):
    def __init__(self):
        super().__init__("ValidationAgent")
        self.name_threshold = 0.85
        self.address_threshold = 0.80
    
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        provider = data.get('provider', {})
        npi = provider.get('npi', '')
        
        if not npi or not is_valid_npi(npi):
            self.log_warning(f"Invalid or missing NPI for provider {provider.get('provider_id')}")
            return {
                'success': False,
                'error': 'Invalid or missing NPI',
                'fields': {}
            }
        
        self.log_info(f"Looking up NPI {npi} for provider {provider.get('provider_id')}")
        
        npi_data = await npi_service.lookup_npi(npi)
        
        if not npi_data:
            self.log_warning(f"NPI {npi} not found in registry")
            return {
                'success': False,
                'error': 'NPI not found in registry',
                'fields': {}
            }
        
        fields = self._compare_fields(provider, npi_data)
        
        return {
            'success': True,
            'npi_data': npi_data,
            'fields': fields
        }
    
    def _compare_fields(self, provider: Dict[str, Any], npi_data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        fields = {}
        
        provider_name = provider.get('name', '')
        npi_name = npi_data.get('name', '')
        if npi_name:
            name_score = fuzzy_match_name(provider_name, npi_name)
            fields['name'] = {
                'value': npi_name,
                'confidence': name_score,
                'source': 'NPI',
                'match_type': 'fuzzy',
                'original': provider_name,
                'threshold_met': name_score >= self.name_threshold
            }
        
        provider_address = provider.get('address', '')
        npi_address = npi_data.get('address', '')
        if npi_address:
            address_score = fuzzy_match_address(provider_address, npi_address)
            fields['address'] = {
                'value': npi_address,
                'confidence': address_score,
                'source': 'NPI',
                'match_type': 'partial',
                'original': provider_address,
                'threshold_met': address_score >= self.address_threshold
            }
        
        provider_phone = provider.get('phone', '')
        npi_phone = npi_data.get('phone', '')
        if npi_phone:
            phone_score = fuzzy_match_phone(provider_phone, npi_phone)
            fields['phone'] = {
                'value': npi_phone,
                'confidence': phone_score,
                'source': 'NPI',
                'match_type': 'exact',
                'original': provider_phone,
                'threshold_met': phone_score == 1.0
            }
        
        npi_specialty = npi_data.get('specialty', '')
        if npi_specialty:
            provider_specialty = provider.get('specialty', '')
            if provider_specialty:
                from rapidfuzz import fuzz
                specialty_score = fuzz.ratio(provider_specialty.lower(), npi_specialty.lower()) / 100.0
            else:
                specialty_score = 0.9
            
            fields['specialty'] = {
                'value': npi_specialty,
                'confidence': specialty_score,
                'source': 'NPI',
                'match_type': 'fuzzy',
                'original': provider_specialty
            }
        
        npi_license = npi_data.get('license_number', '')
        if npi_license:
            fields['license_number'] = {
                'value': npi_license,
                'confidence': 0.95,
                'source': 'NPI',
                'match_type': 'exact',
                'original': provider.get('license_number', '')
            }
        
        return fields


validation_agent = ValidationAgent()
