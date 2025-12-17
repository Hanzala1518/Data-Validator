import re
from typing import Optional


def normalize_text(text: str) -> str:
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s\-\.,]', '', text)
    return text


def normalize_phone(phone: str) -> str:
    if not phone:
        return ""
    digits = re.sub(r'\D', '', phone)
    if len(digits) == 11 and digits.startswith('1'):
        digits = digits[1:]
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return digits


def normalize_address(address: str) -> str:
    if not address:
        return ""
    address = address.lower().strip()
    replacements = {
        r'\bstreet\b': 'st',
        r'\bst\.': 'st',
        r'\bavenue\b': 'ave',
        r'\bave\.': 'ave',
        r'\bboulevard\b': 'blvd',
        r'\bblvd\.': 'blvd',
        r'\bdrive\b': 'dr',
        r'\bdr\.': 'dr',
        r'\broad\b': 'rd',
        r'\brd\.': 'rd',
        r'\blane\b': 'ln',
        r'\bln\.': 'ln',
        r'\bcourt\b': 'ct',
        r'\bct\.': 'ct',
        r'\bsuite\b': 'ste',
        r'\bste\.': 'ste',
        r'\bapartment\b': 'apt',
        r'\bapt\.': 'apt',
        r'\bnorth\b': 'n',
        r'\bsouth\b': 's',
        r'\beast\b': 'e',
        r'\bwest\b': 'w',
    }
    for pattern, replacement in replacements.items():
        address = re.sub(pattern, replacement, address)
    address = re.sub(r'\s+', ' ', address)
    address = re.sub(r'[^\w\s\-\.,#]', '', address)
    return address.strip()


def normalize_name(name: str) -> str:
    if not name:
        return ""
    name = name.lower().strip()
    prefixes = ['dr', 'dr.', 'mr', 'mr.', 'mrs', 'mrs.', 'ms', 'ms.']
    suffixes = ['md', 'm.d.', 'do', 'd.o.', 'phd', 'ph.d.', 'jr', 'jr.', 'sr', 'sr.', 
                'ii', 'iii', 'iv', 'np', 'pa', 'rn', 'lpn', 'cna', 'dds', 'dmd']
    words = name.split()
    filtered_words = []
    for word in words:
        clean_word = word.replace('.', '').replace(',', '')
        if clean_word not in prefixes and clean_word not in suffixes:
            filtered_words.append(clean_word)
    return ' '.join(filtered_words)


def extract_npi_from_text(text: str) -> Optional[str]:
    if not text:
        return None
    patterns = [
        r'\b(\d{10})\b',
        r'npi[:\s#]*(\d{10})\b',
        r'national\s*provider\s*identifier[:\s#]*(\d{10})\b',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def extract_phone_from_text(text: str) -> Optional[str]:
    if not text:
        return None
    patterns = [
        r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
        r'\d{3}[-.\s]\d{3}[-.\s]\d{4}',
        r'\d{10}',
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return normalize_phone(match.group())
    return None


def extract_license_from_text(text: str) -> Optional[str]:
    if not text:
        return None
    patterns = [
        r'license[:\s#]*([A-Z0-9]{5,15})\b',
        r'lic[:\s#]*([A-Z0-9]{5,15})\b',
        r'\b([A-Z]{2}\d{6,10})\b',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).upper()
    return None


def extract_address_from_text(text: str) -> Optional[str]:
    if not text:
        return None
    patterns = [
        r'\d+\s+[\w\s]+(?:street|st|avenue|ave|boulevard|blvd|drive|dr|road|rd|lane|ln|way|court|ct)[,\s]+[\w\s]+,?\s*[A-Z]{2}\s*\d{5}(?:-\d{4})?',
        r'\d+\s+[\w\s]+(?:street|st|avenue|ave|boulevard|blvd|drive|dr|road|rd|lane|ln|way|court|ct)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group().strip()
    return None
