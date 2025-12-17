import pytest
import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.src.utils.text_processing import (
    normalize_text,
    normalize_phone,
    normalize_address,
    normalize_name,
    extract_npi_from_text,
    extract_phone_from_text
)

from backend.src.utils.validators import (
    is_valid_npi,
    is_valid_phone,
    is_valid_address,
    fuzzy_match_name,
    fuzzy_match_address,
    fuzzy_match_phone
)

from backend.src.utils.confidence_scoring import (
    calculate_weighted_confidence,
    determine_decision
)


class TestTextProcessing:
    def test_normalize_phone_10_digits(self):
        result = normalize_phone("5551234567")
        assert result == "(555) 123-4567"
    
    def test_normalize_phone_with_country_code(self):
        result = normalize_phone("15551234567")
        assert result == "(555) 123-4567"
    
    def test_normalize_phone_formatted(self):
        result = normalize_phone("(555) 123-4567")
        assert result == "(555) 123-4567"
    
    def test_normalize_address_abbreviations(self):
        result = normalize_address("123 Main Street, New York, NY 10001")
        assert "st" in result
        assert "street" not in result
    
    def test_normalize_name_removes_titles(self):
        result = normalize_name("Dr. John Smith MD")
        assert result == "john smith"
    
    def test_extract_npi_from_text(self):
        text = "Provider NPI: 1234567893"
        result = extract_npi_from_text(text)
        assert result == "1234567893"
    
    def test_extract_phone_from_text(self):
        text = "Contact: (555) 123-4567"
        result = extract_phone_from_text(text)
        assert result is not None


class TestValidators:
    def test_valid_npi_checksum(self):
        assert is_valid_npi("1679576722") == True
        assert is_valid_npi("1295723567") == True
        assert is_valid_npi("1245319599") == True
    
    def test_invalid_npi_wrong_length(self):
        assert is_valid_npi("123456") == False
    
    def test_invalid_npi_non_numeric(self):
        assert is_valid_npi("123456789a") == False
    
    def test_valid_phone(self):
        assert is_valid_phone("2125551234") == True
    
    def test_invalid_phone_short(self):
        assert is_valid_phone("555123") == False
    
    def test_valid_address(self):
        assert is_valid_address("123 Main Street, City, ST 12345") == True
    
    def test_invalid_address_too_short(self):
        assert is_valid_address("123") == False
    
    def test_fuzzy_match_name_exact(self):
        score = fuzzy_match_name("John Smith", "John Smith")
        assert score == 1.0
    
    def test_fuzzy_match_name_similar(self):
        score = fuzzy_match_name("John Smith", "John A Smith")
        assert score > 0.8
    
    def test_fuzzy_match_phone_exact(self):
        score = fuzzy_match_phone("5551234567", "(555) 123-4567")
        assert score == 1.0
    
    def test_fuzzy_match_phone_different(self):
        score = fuzzy_match_phone("5551234567", "5559876543")
        assert score == 0.0


class TestConfidenceScoring:
    def test_weighted_confidence_high(self):
        validations = {
            'npi': {'confidence': 0.95},
            'ocr': {'confidence': 0.80},
        }
        result = calculate_weighted_confidence(validations)
        assert result > 0.8
    
    def test_weighted_confidence_low(self):
        validations = {
            'npi': {'confidence': 0.3},
            'ocr': {'confidence': 0.2},
        }
        result = calculate_weighted_confidence(validations)
        assert result < 0.5
    
    def test_determine_decision_auto_approve(self):
        decision = determine_decision(0.85)
        assert decision == 'auto_approved'
    
    def test_determine_decision_qa_required(self):
        decision = determine_decision(0.65)
        assert decision == 'qa_required'
    
    def test_determine_decision_rejected(self):
        decision = determine_decision(0.3)
        assert decision == 'rejected'


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
