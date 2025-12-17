import re
from typing import Optional
from rapidfuzz import fuzz

from backend.src.utils.text_processing import normalize_phone, normalize_address, normalize_name


def is_valid_npi(npi: str) -> bool:
    if not npi:
        return False
    npi = re.sub(r'\D', '', npi)
    if len(npi) != 10:
        return False
    if not npi.isdigit():
        return False
    prefix = "80840"
    full_number = prefix + npi
    total = 0
    for i, digit in enumerate(reversed(full_number)):
        d = int(digit)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d = d // 10 + d % 10
        total += d
    return total % 10 == 0


def is_valid_phone(phone: str) -> bool:
    if not phone:
        return False
    digits = re.sub(r'\D', '', phone)
    if len(digits) == 11 and digits.startswith('1'):
        digits = digits[1:]
    if len(digits) != 10:
        return False
    if digits[0] in '01':
        return False
    if digits[3] in '01':
        return False
    return True


def is_valid_address(address: str) -> bool:
    if not address:
        return False
    if len(address) < 10:
        return False
    has_number = bool(re.search(r'\d+', address))
    has_street = bool(re.search(
        r'\b(street|st|avenue|ave|boulevard|blvd|drive|dr|road|rd|lane|ln|way|court|ct|place|pl|circle|cir)\b',
        address.lower()
    ))
    return has_number and has_street


def fuzzy_match_name(name1: str, name2: str) -> float:
    if not name1 or not name2:
        return 0.0
    norm1 = normalize_name(name1)
    norm2 = normalize_name(name2)
    if not norm1 or not norm2:
        return 0.0
    ratio = fuzz.ratio(norm1, norm2)
    token_sort = fuzz.token_sort_ratio(norm1, norm2)
    token_set = fuzz.token_set_ratio(norm1, norm2)
    return max(ratio, token_sort, token_set) / 100.0


def fuzzy_match_address(addr1: str, addr2: str) -> float:
    if not addr1 or not addr2:
        return 0.0
    norm1 = normalize_address(addr1)
    norm2 = normalize_address(addr2)
    if not norm1 or not norm2:
        return 0.0
    partial = fuzz.partial_ratio(norm1, norm2)
    token_set = fuzz.token_set_ratio(norm1, norm2)
    return max(partial, token_set) / 100.0


def fuzzy_match_phone(phone1: str, phone2: str) -> float:
    if not phone1 or not phone2:
        return 0.0
    norm1 = normalize_phone(phone1)
    norm2 = normalize_phone(phone2)
    if not norm1 or not norm2:
        return 0.0
    digits1 = re.sub(r'\D', '', norm1)
    digits2 = re.sub(r'\D', '', norm2)
    if digits1 == digits2:
        return 1.0
    return 0.0


def validate_field(field_name: str, original: str, candidate: str) -> float:
    field_matchers = {
        'name': fuzzy_match_name,
        'address': fuzzy_match_address,
        'phone': fuzzy_match_phone,
    }
    matcher = field_matchers.get(field_name.lower())
    if matcher:
        return matcher(original, candidate)
    if not original or not candidate:
        return 0.0
    return fuzz.ratio(original.lower(), candidate.lower()) / 100.0
