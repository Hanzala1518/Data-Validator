from typing import Dict, Any
from backend.src.agents.base_agent import BaseAgent
from backend.src.services.ocr_service import ocr_service
from backend.src.database import create_document


class OCRAgent(BaseAgent):
    def __init__(self):
        super().__init__("OCRAgent")
    
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        pdf_path = data.get('pdf_path', '')
        provider_id = data.get('provider_id', '')
        provider_uuid = data.get('provider_uuid', '')
        
        if not pdf_path:
            self.log_error("No PDF path provided")
            return {
                'success': False,
                'error': 'No PDF path provided',
                'fields': {}
            }
        
        self.log_info(f"Processing document {pdf_path} for provider {provider_id}")
        
        result = ocr_service.process_document(pdf_path)
        
        if not result['success']:
            self.log_error(f"OCR failed: {result.get('error', 'Unknown error')}")
            return {
                'success': False,
                'error': result.get('error', 'OCR failed'),
                'fields': {}
            }
        
        try:
            import os
            doc_data = {
                'provider_id': provider_uuid,
                'file_name': os.path.basename(pdf_path),
                'file_path': pdf_path,
                'file_type': os.path.splitext(pdf_path)[1].lower(),
                'ocr_text': result.get('text', '')[:10000],
                'ocr_confidence': result.get('confidence', 0.0)
            }
            create_document(doc_data)
            self.log_info(f"Stored OCR document for provider {provider_id}")
        except Exception as e:
            self.log_error(f"Failed to store document: {str(e)}")
        
        return {
            'success': True,
            'text': result.get('text', ''),
            'confidence': result.get('confidence', 0.0),
            'fields': result.get('fields', {})
        }


ocr_agent = OCRAgent()
