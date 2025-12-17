import os
import re
from typing import Dict, Any, Optional, List
from PIL import Image
import pytesseract

try:
    from pdf2image import convert_from_path
    PDF2IMAGE_AVAILABLE = True
except ImportError:
    PDF2IMAGE_AVAILABLE = False

from backend.src.config import settings
from backend.src.utils.text_processing import (
    extract_npi_from_text,
    extract_phone_from_text,
    extract_license_from_text,
    extract_address_from_text
)


class OCRService:
    def __init__(self):
        self.dpi = 300
        self.demo_mode = settings.DEMO_MODE
    
    def extract_text_from_pdf(self, pdf_path: str) -> Dict[str, Any]:
        if not os.path.exists(pdf_path):
            return {
                'success': False,
                'error': 'File not found',
                'text': '',
                'confidence': 0.0
            }
        
        if not PDF2IMAGE_AVAILABLE:
            return {
                'success': False,
                'error': 'pdf2image not available',
                'text': '',
                'confidence': 0.0
            }
        
        try:
            images = convert_from_path(pdf_path, dpi=self.dpi)
            
            all_text = []
            total_confidence = 0.0
            
            for i, image in enumerate(images):
                data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
                
                page_text = []
                page_confidences = []
                
                for j, text in enumerate(data['text']):
                    if text.strip():
                        page_text.append(text)
                        conf = data['conf'][j]
                        if conf > 0:
                            page_confidences.append(conf)
                
                all_text.append(' '.join(page_text))
                if page_confidences:
                    total_confidence += sum(page_confidences) / len(page_confidences)
            
            full_text = '\n'.join(all_text)
            avg_confidence = total_confidence / len(images) if images else 0.0
            
            return {
                'success': True,
                'text': full_text,
                'confidence': avg_confidence / 100.0,
                'page_count': len(images)
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0.0
            }
    
    def extract_text_from_image(self, image_path: str) -> Dict[str, Any]:
        if not os.path.exists(image_path):
            return {
                'success': False,
                'error': 'File not found',
                'text': '',
                'confidence': 0.0
            }
        
        try:
            image = Image.open(image_path)
            data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
            
            text_parts = []
            confidences = []
            
            for i, text in enumerate(data['text']):
                if text.strip():
                    text_parts.append(text)
                    conf = data['conf'][i]
                    if conf > 0:
                        confidences.append(conf)
            
            full_text = ' '.join(text_parts)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0
            
            return {
                'success': True,
                'text': full_text,
                'confidence': avg_confidence / 100.0
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'text': '',
                'confidence': 0.0
            }
    
    def extract_provider_fields(self, text: str) -> Dict[str, Dict[str, Any]]:
        fields = {}
        
        npi = extract_npi_from_text(text)
        if npi:
            fields['npi'] = {
                'value': npi,
                'confidence': 0.9,
                'source': 'OCR'
            }
        
        phone = extract_phone_from_text(text)
        if phone:
            fields['phone'] = {
                'value': phone,
                'confidence': 0.85,
                'source': 'OCR'
            }
        
        license_num = extract_license_from_text(text)
        if license_num:
            fields['license_number'] = {
                'value': license_num,
                'confidence': 0.8,
                'source': 'OCR'
            }
        
        address = extract_address_from_text(text)
        if address:
            fields['address'] = {
                'value': address,
                'confidence': 0.75,
                'source': 'OCR'
            }
        
        name = self._extract_name_from_text(text)
        if name:
            fields['name'] = {
                'value': name,
                'confidence': 0.7,
                'source': 'OCR'
            }
        
        return fields
    
    def _extract_name_from_text(self, text: str) -> Optional[str]:
        patterns = [
            r'(?:dr\.?|doctor)\s+([A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+)',
            r'provider[:\s]+([A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+)',
            r'name[:\s]+([A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+)',
            r'^([A-Z][a-z]+(?:\s+[A-Z]\.?)?\s+[A-Z][a-z]+),?\s*(?:MD|DO|NP|PA)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                return match.group(1).strip()
        
        return None
    
    def process_document(self, file_path: str) -> Dict[str, Any]:
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            extraction = self.extract_text_from_pdf(file_path)
        elif ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
            extraction = self.extract_text_from_image(file_path)
        else:
            return {
                'success': False,
                'error': f'Unsupported file type: {ext}',
                'fields': {},
                'text': '',
                'confidence': 0.0
            }
        
        if not extraction['success']:
            return extraction
        
        fields = self.extract_provider_fields(extraction['text'])
        
        return {
            'success': True,
            'text': extraction['text'],
            'confidence': extraction['confidence'],
            'fields': fields
        }


ocr_service = OCRService()
