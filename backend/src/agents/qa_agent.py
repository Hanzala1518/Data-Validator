from typing import Dict, Any, List
from backend.src.agents.base_agent import BaseAgent
from backend.src.utils.confidence_scoring import (
    aggregate_field_validations,
    determine_decision
)
from backend.src.database import create_validation_field, update_provider
from backend.src.config import settings


class QAAgent(BaseAgent):
    def __init__(self):
        super().__init__("QAAgent")
    
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        provider_uuid = data.get('provider_uuid', '')
        provider = data.get('provider', {})
        npi_results = data.get('npi_results', {})
        ocr_results = data.get('ocr_results', {})
        
        if not provider_uuid:
            self.log_error("No provider UUID provided")
            return {
                'success': False,
                'error': 'No provider UUID provided'
            }
        
        self.log_info(f"Aggregating validation results for provider {provider.get('provider_id')}")
        
        field_names = ['name', 'address', 'phone', 'specialty', 'license_number', 'npi']
        aggregated_results = []
        
        for field_name in field_names:
            original_value = provider.get(field_name, '')
            candidates = []
            
            if field_name in npi_results:
                npi_field = npi_results[field_name]
                candidates.append({
                    'value': npi_field.get('value', ''),
                    'confidence': npi_field.get('confidence', 0.0),
                    'source': 'NPI'
                })
            
            if field_name in ocr_results:
                ocr_field = ocr_results[field_name]
                candidates.append({
                    'value': ocr_field.get('value', ''),
                    'confidence': ocr_field.get('confidence', 0.0),
                    'source': 'OCR'
                })
            
            if original_value:
                candidates.append({
                    'value': original_value,
                    'confidence': settings.WEIGHT_CSV,
                    'source': 'CSV'
                })
            
            if candidates:
                result = aggregate_field_validations(field_name, original_value, candidates)
                aggregated_results.append(result)
                
                try:
                    field_data = {
                        'provider_id': provider_uuid,
                        'field_name': field_name,
                        'original_value': original_value,
                        'candidate_value': result['candidate_value'],
                        'confidence_score': result['confidence_score'],
                        'sources_used': result['sources_used'],
                        'decision': result['decision']
                    }
                    create_validation_field(field_data)
                except Exception as e:
                    self.log_error(f"Failed to create validation field: {str(e)}")
        
        if not aggregated_results:
            avg_confidence = 0.0
        else:
            avg_confidence = sum(r['confidence_score'] for r in aggregated_results) / len(aggregated_results)
        
        overall_decision = determine_decision(avg_confidence)
        
        status_mapping = {
            'auto_approved': 'validated',
            'qa_required': 'qa_required',
            'rejected': 'rejected'
        }
        
        try:
            update_provider(provider_uuid, {
                'status': status_mapping.get(overall_decision, 'pending')
            })
            self.log_info(f"Updated provider status to {overall_decision}")
        except Exception as e:
            self.log_error(f"Failed to update provider status: {str(e)}")
        
        return {
            'success': True,
            'overall_decision': overall_decision,
            'average_confidence': avg_confidence,
            'field_results': aggregated_results
        }


qa_agent = QAAgent()
