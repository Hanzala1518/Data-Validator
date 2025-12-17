from typing import Dict, List, Any
from backend.src.config import settings


def calculate_weighted_confidence(
    validations: Dict[str, Dict[str, Any]],
    source_weights: Dict[str, float] = None
) -> float:
    if source_weights is None:
        source_weights = {
            'npi': settings.WEIGHT_NPI,
            'ocr': settings.WEIGHT_OCR,
            'csv': settings.WEIGHT_CSV,
        }
    
    total_weight = 0.0
    weighted_sum = 0.0
    
    for source, data in validations.items():
        source_key = source.lower()
        weight = source_weights.get(source_key, 0.1)
        confidence = data.get('confidence', 0.0)
        
        weighted_sum += weight * confidence
        total_weight += weight
    
    if total_weight == 0:
        return 0.0
    
    return weighted_sum / total_weight


def calculate_field_confidence(
    candidates: List[Dict[str, Any]],
    source_weights: Dict[str, float] = None
) -> Dict[str, Any]:
    if source_weights is None:
        source_weights = {
            'npi': settings.WEIGHT_NPI,
            'ocr': settings.WEIGHT_OCR,
            'csv': settings.WEIGHT_CSV,
        }
    
    if not candidates:
        return {
            'final_value': '',
            'final_confidence': 0.0,
            'sources': []
        }
    
    best_candidate = None
    best_score = 0.0
    
    for candidate in candidates:
        source = candidate.get('source', '').lower()
        weight = source_weights.get(source, 0.1)
        confidence = candidate.get('confidence', 0.0)
        weighted_score = weight * confidence
        
        if weighted_score > best_score:
            best_score = weighted_score
            best_candidate = candidate
    
    if not best_candidate:
        return {
            'final_value': '',
            'final_confidence': 0.0,
            'sources': []
        }
    
    total_confidence = sum(c.get('confidence', 0) * source_weights.get(c.get('source', '').lower(), 0.1) 
                          for c in candidates)
    total_weight = sum(source_weights.get(c.get('source', '').lower(), 0.1) for c in candidates)
    
    normalized_confidence = total_confidence / total_weight if total_weight > 0 else 0.0
    
    return {
        'final_value': best_candidate.get('value', ''),
        'final_confidence': min(normalized_confidence, 1.0),
        'sources': [c.get('source', '') for c in candidates]
    }


def determine_decision(confidence: float) -> str:
    if confidence >= settings.AUTO_APPROVE_THRESHOLD:
        return 'auto_approved'
    elif confidence >= settings.QA_THRESHOLD:
        return 'qa_required'
    else:
        return 'rejected'


def aggregate_field_validations(
    field_name: str,
    original_value: str,
    candidates: List[Dict[str, Any]]
) -> Dict[str, Any]:
    field_result = calculate_field_confidence(candidates)
    decision = determine_decision(field_result['final_confidence'])
    
    return {
        'field_name': field_name,
        'original_value': original_value,
        'candidate_value': field_result['final_value'],
        'confidence_score': field_result['final_confidence'],
        'sources_used': field_result['sources'],
        'decision': decision
    }
