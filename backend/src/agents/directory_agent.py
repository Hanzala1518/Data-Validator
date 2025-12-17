import os
import io
from typing import Dict, Any, List
from datetime import datetime
import pandas as pd

from backend.src.agents.base_agent import BaseAgent
from backend.src.database import get_providers_by_job, get_validation_fields, get_job
from backend.src.config import settings

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


class DirectoryAgent(BaseAgent):
    def __init__(self):
        super().__init__("DirectoryAgent")
    
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        job_id = data.get('job_id', '')
        export_type = data.get('export_type', 'csv')
        
        if not job_id:
            self.log_error("No job ID provided")
            return {
                'success': False,
                'error': 'No job ID provided'
            }
        
        self.log_info(f"Generating {export_type} export for job {job_id}")
        
        providers = get_providers_by_job(job_id, limit=1000, offset=0)
        
        if not providers:
            return {
                'success': False,
                'error': 'No providers found for this job'
            }
        
        enriched_providers = []
        for provider in providers:
            validation_fields = get_validation_fields(provider['id'])
            
            field_map = {}
            avg_confidence = 0.0
            
            for field in validation_fields:
                field_map[field['field_name']] = {
                    'validated_value': field['candidate_value'],
                    'confidence': field['confidence_score'],
                    'decision': field['decision']
                }
                avg_confidence += field['confidence_score']
            
            if validation_fields:
                avg_confidence /= len(validation_fields)
            
            enriched = {
                'provider_id': provider['provider_id'],
                'name': provider['name'],
                'validated_name': field_map.get('name', {}).get('validated_value', provider['name']),
                'address': provider['address'],
                'validated_address': field_map.get('address', {}).get('validated_value', provider['address']),
                'phone': provider['phone'],
                'validated_phone': field_map.get('phone', {}).get('validated_value', provider['phone']),
                'specialty': provider['specialty'],
                'validated_specialty': field_map.get('specialty', {}).get('validated_value', provider['specialty']),
                'npi': provider['npi'],
                'license_number': provider['license_number'],
                'status': provider['status'],
                'average_confidence': round(avg_confidence, 2)
            }
            enriched_providers.append(enriched)
        
        if export_type == 'csv':
            return self._generate_csv(enriched_providers, job_id)
        elif export_type == 'pdf':
            return self._generate_pdf(enriched_providers, job_id)
        else:
            return {
                'success': False,
                'error': f'Unsupported export type: {export_type}'
            }
    
    def _generate_csv(self, providers: List[Dict[str, Any]], job_id: str) -> Dict[str, Any]:
        try:
            df = pd.DataFrame(providers)
            
            output = io.BytesIO()
            df.to_csv(output, index=False)
            output.seek(0)
            
            return {
                'success': True,
                'content': output.getvalue(),
                'filename': f'providers_export_{job_id}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv',
                'content_type': 'text/csv'
            }
            
        except Exception as e:
            self.log_error(f"Failed to generate CSV: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _generate_pdf(self, providers: List[Dict[str, Any]], job_id: str) -> Dict[str, Any]:
        if not REPORTLAB_AVAILABLE:
            return {
                'success': False,
                'error': 'ReportLab not available for PDF generation'
            }
        
        try:
            job = get_job(job_id)
            job_name = job.get('job_name', 'Unknown') if job else 'Unknown'
            
            output = io.BytesIO()
            doc = SimpleDocTemplate(output, pagesize=letter)
            styles = getSampleStyleSheet()
            elements = []
            
            title = Paragraph(f"Provider Validation Report - {job_name}", styles['Title'])
            elements.append(title)
            elements.append(Spacer(1, 12))
            
            summary_data = [
                ['Total Providers', str(len(providers))],
                ['Validated', str(sum(1 for p in providers if p['status'] == 'validated'))],
                ['QA Required', str(sum(1 for p in providers if p['status'] == 'qa_required'))],
                ['Rejected', str(sum(1 for p in providers if p['status'] == 'rejected'))],
                ['Generated', datetime.now().strftime('%Y-%m-%d %H:%M:%S')]
            ]
            
            summary_table = Table(summary_data, colWidths=[150, 150])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('PADDING', (0, 0), (-1, -1), 6),
            ]))
            elements.append(summary_table)
            elements.append(Spacer(1, 24))
            
            provider_header = Paragraph("Provider Details", styles['Heading2'])
            elements.append(provider_header)
            elements.append(Spacer(1, 12))
            
            table_data = [['Provider ID', 'Name', 'Status', 'Confidence']]
            for p in providers[:50]:
                table_data.append([
                    p['provider_id'][:15],
                    p['name'][:25] if p['name'] else 'N/A',
                    p['status'],
                    f"{p['average_confidence']:.0%}"
                ])
            
            provider_table = Table(table_data, colWidths=[100, 200, 100, 80])
            provider_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('PADDING', (0, 0), (-1, -1), 4),
            ]))
            elements.append(provider_table)
            
            doc.build(elements)
            output.seek(0)
            
            return {
                'success': True,
                'content': output.getvalue(),
                'filename': f'providers_report_{job_id}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf',
                'content_type': 'application/pdf'
            }
            
        except Exception as e:
            self.log_error(f"Failed to generate PDF: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def generate_email_draft(self, job_id: str) -> str:
        job = get_job(job_id)
        if not job:
            return "Error: Job not found"
        
        providers = get_providers_by_job(job_id, limit=1000, offset=0)
        
        validated = sum(1 for p in providers if p['status'] == 'validated')
        qa_required = sum(1 for p in providers if p['status'] == 'qa_required')
        rejected = sum(1 for p in providers if p['status'] == 'rejected')
        
        email = f"""
Subject: Provider Validation Report - {job['job_name']}

Dear Team,

The provider validation job "{job['job_name']}" has been completed. Here is a summary:

Total Providers Processed: {len(providers)}
- Auto-Approved: {validated}
- Requires QA Review: {qa_required}
- Rejected: {rejected}

{f"Please review the {qa_required} providers that require QA attention." if qa_required > 0 else "All providers have been processed successfully."}

The full report is attached to this email.

Best regards,
Provider Validation System
        """
        
        return email.strip()


directory_agent = DirectoryAgent()
