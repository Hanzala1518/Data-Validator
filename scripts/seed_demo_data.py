#!/usr/bin/env python3
import os
import sys
import random
import string

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


FIRST_NAMES = [
    "John", "Jane", "Michael", "Sarah", "David", "Emily", "Robert", "Lisa",
    "William", "Jennifer", "James", "Amanda", "Richard", "Jessica", "Thomas",
    "Ashley", "Charles", "Melissa", "Daniel", "Stephanie", "Matthew", "Nicole",
    "Anthony", "Elizabeth", "Mark", "Rachel", "Steven", "Michelle", "Paul", "Laura"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Martin", "Lee", "Thompson", "White", "Harris",
    "Clark", "Lewis", "Robinson", "Walker", "Young", "Allen", "King"
]

SPECIALTIES = [
    "Family Medicine", "Internal Medicine", "Pediatrics", "Cardiology",
    "Dermatology", "Orthopedics", "Neurology", "Psychiatry", "Oncology",
    "Emergency Medicine", "Anesthesiology", "Radiology", "Surgery",
    "Obstetrics and Gynecology", "Ophthalmology", "Urology", "Endocrinology"
]

STREETS = [
    "Main St", "Oak Ave", "Maple Dr", "Washington Blvd", "Park Rd",
    "Cedar Ln", "Elm St", "Pine Ave", "Lake Dr", "River Rd",
    "Highland Ave", "Valley Rd", "Mountain View Dr", "Sunset Blvd", "Ocean Ave"
]

CITIES = [
    ("New York", "NY", "10001"), ("Los Angeles", "CA", "90001"),
    ("Chicago", "IL", "60601"), ("Houston", "TX", "77001"),
    ("Phoenix", "AZ", "85001"), ("Philadelphia", "PA", "19101"),
    ("San Antonio", "TX", "78201"), ("San Diego", "CA", "92101"),
    ("Dallas", "TX", "75201"), ("San Jose", "CA", "95101"),
    ("Austin", "TX", "73301"), ("Denver", "CO", "80201"),
    ("Boston", "MA", "02101"), ("Seattle", "WA", "98101"),
    ("Miami", "FL", "33101")
]

VALID_NPIS = [
    "1679576722", "1295723567", "1245319599", "1982662263", "1003906470",
    "1134156739", "1598750123", "1487692347", "1376524819", "1265478932"
]


def generate_npi():
    if random.random() < 0.2:
        return random.choice(VALID_NPIS)
    return ''.join(random.choices(string.digits, k=10))


def generate_phone():
    area = random.randint(200, 999)
    exchange = random.randint(200, 999)
    subscriber = random.randint(1000, 9999)
    return f"({area}) {exchange}-{subscriber}"


def generate_address():
    number = random.randint(100, 9999)
    street = random.choice(STREETS)
    city, state, zip_code = random.choice(CITIES)
    suite = f", Suite {random.randint(100, 999)}" if random.random() < 0.3 else ""
    return f"{number} {street}{suite}, {city}, {state} {zip_code}"


def generate_license():
    state = random.choice([c[1] for c in CITIES])
    number = ''.join(random.choices(string.digits, k=8))
    return f"{state}{number}"


def generate_providers(count=50):
    providers = []
    
    for i in range(count):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        
        provider = {
            'provider_id': f'P{i+1:05d}',
            'name': f"Dr. {first} {last}",
            'address': generate_address(),
            'phone': generate_phone(),
            'specialty': random.choice(SPECIALTIES),
            'npi': generate_npi(),
            'license_number': generate_license()
        }
        providers.append(provider)
    
    return providers


def create_demo_csv(providers, output_path):
    df = pd.DataFrame(providers)
    df.to_csv(output_path, index=False)
    print(f"Created demo CSV: {output_path}")
    return output_path


def create_demo_pdfs(providers, output_dir, count=10):
    if not REPORTLAB_AVAILABLE:
        print("ReportLab not available, skipping PDF generation")
        return []
    
    os.makedirs(output_dir, exist_ok=True)
    pdf_paths = []
    
    selected = random.sample(providers, min(count, len(providers)))
    
    for provider in selected:
        provider_id = provider['provider_id']
        pdf_path = os.path.join(output_dir, f"{provider_id}.pdf")
        
        try:
            doc = SimpleDocTemplate(pdf_path, pagesize=letter)
            styles = getSampleStyleSheet()
            elements = []
            
            elements.append(Paragraph("PROVIDER CREDENTIALS", styles['Title']))
            elements.append(Spacer(1, 20))
            
            elements.append(Paragraph(f"<b>Provider Name:</b> {provider['name']}", styles['Normal']))
            elements.append(Spacer(1, 10))
            
            elements.append(Paragraph(f"<b>NPI Number:</b> {provider['npi']}", styles['Normal']))
            elements.append(Spacer(1, 10))
            
            elements.append(Paragraph(f"<b>License Number:</b> {provider['license_number']}", styles['Normal']))
            elements.append(Spacer(1, 10))
            
            elements.append(Paragraph(f"<b>Specialty:</b> {provider['specialty']}", styles['Normal']))
            elements.append(Spacer(1, 10))
            
            elements.append(Paragraph(f"<b>Practice Address:</b> {provider['address']}", styles['Normal']))
            elements.append(Spacer(1, 10))
            
            elements.append(Paragraph(f"<b>Phone:</b> {provider['phone']}", styles['Normal']))
            elements.append(Spacer(1, 30))
            
            elements.append(Paragraph("This document certifies the credentials of the above-named healthcare provider.", styles['Normal']))
            
            doc.build(elements)
            pdf_paths.append(pdf_path)
            print(f"Created demo PDF: {pdf_path}")
            
        except Exception as e:
            print(f"Failed to create PDF for {provider_id}: {str(e)}")
    
    return pdf_paths


def main():
    print("Generating demo data...")
    
    demo_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'demo_data')
    os.makedirs(demo_dir, exist_ok=True)
    
    providers = generate_providers(50)
    print(f"Generated {len(providers)} demo providers")
    
    csv_path = os.path.join(demo_dir, 'demo_providers.csv')
    create_demo_csv(providers, csv_path)
    
    pdf_dir = os.path.join(demo_dir, 'pdfs')
    create_demo_pdfs(providers, pdf_dir, count=10)
    
    print("\nDemo data generation complete!")
    print(f"CSV file: {csv_path}")
    print(f"PDF files: {pdf_dir}")


if __name__ == "__main__":
    main()
