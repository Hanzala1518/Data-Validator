import asyncio
from typing import Dict, Any, List, Optional
from datetime import datetime
import os

from backend.src.config import settings
from backend.src.database import (
    create_job, get_job, update_job,
    create_provider, get_provider, update_provider,
    get_providers_by_job
)
from backend.src.services.file_service import file_service
from backend.src.agents.validation_agent import validation_agent
from backend.src.agents.ocr_agent import ocr_agent
from backend.src.agents.qa_agent import qa_agent
from backend.src.agents.directory_agent import directory_agent
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Orchestrator")


class Orchestrator:
    def __init__(self):
        self.semaphore = asyncio.Semaphore(settings.PARALLEL_WORKERS)
        self.max_batch_size = settings.MAX_BATCH_SIZE
    
    async def create_and_start_job(
        self,
        job_name: str,
        csv_path: str,
        pdf_paths: List[str] = None
    ) -> Dict[str, Any]:
        try:
            job = create_job(job_name)
            job_id = job['id']
            logger.info(f"Created job {job_id}: {job_name}")
            
            providers_data = file_service.parse_csv(csv_path)
            
            if len(providers_data) > self.max_batch_size:
                providers_data = providers_data[:self.max_batch_size]
                logger.warning(f"Truncated to {self.max_batch_size} providers")
            
            update_job(job_id, {
                'status': 'processing',
                'total_count': len(providers_data)
            })
            
            created_providers = []
            for provider_data in providers_data:
                provider_data['job_id'] = job_id
                provider = create_provider(provider_data)
                created_providers.append(provider)
            
            logger.info(f"Created {len(created_providers)} providers for job {job_id}")
            
            pdf_map = {}
            if pdf_paths:
                provider_ids = [p['provider_id'] for p in created_providers]
                for pdf_path in pdf_paths:
                    filename = os.path.basename(pdf_path)
                    matched_id = file_service.match_pdf_to_provider(filename, provider_ids)
                    if matched_id:
                        pdf_map[matched_id] = pdf_path
                        logger.info(f"Matched PDF {filename} to provider {matched_id}")
            
            return {
                'job_id': job_id,
                'providers': created_providers,
                'pdf_map': pdf_map
            }
            
        except Exception as e:
            logger.error(f"Failed to create job: {str(e)}")
            raise
    
    async def process_batch(self, job_id: str, pdf_map: Dict[str, str] = None) -> Dict[str, Any]:
        try:
            job = get_job(job_id)
            if not job:
                raise ValueError(f"Job {job_id} not found")
            
            update_job(job_id, {'status': 'processing'})
            
            providers = get_providers_by_job(job_id, limit=self.max_batch_size, offset=0)
            
            if not providers:
                update_job(job_id, {
                    'status': 'completed',
                    'completed_at': datetime.utcnow()
                })
                return {'success': True, 'processed': 0}
            
            pdf_map = pdf_map or {}
            
            tasks = []
            for provider in providers:
                task = self._process_provider(provider, pdf_map)
                tasks.append(task)
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            auto_approved = 0
            qa_required = 0
            rejected = 0
            processed = 0
            
            for i, result in enumerate(results):
                if isinstance(result, Exception):
                    logger.error(f"Provider processing error: {str(result)}")
                    rejected += 1
                else:
                    processed += 1
                    decision = result.get('decision', 'rejected')
                    if decision == 'auto_approved':
                        auto_approved += 1
                    elif decision == 'qa_required':
                        qa_required += 1
                    else:
                        rejected += 1
            
            update_job(job_id, {
                'status': 'completed',
                'processed_count': processed,
                'auto_approved_count': auto_approved,
                'qa_required_count': qa_required,
                'rejected_count': rejected,
                'completed_at': datetime.utcnow()
            })
            
            logger.info(f"Job {job_id} completed: {processed} processed, {auto_approved} approved, {qa_required} QA, {rejected} rejected")
            
            return {
                'success': True,
                'processed': processed,
                'auto_approved': auto_approved,
                'qa_required': qa_required,
                'rejected': rejected
            }
            
        except Exception as e:
            logger.error(f"Batch processing failed: {str(e)}")
            update_job(job_id, {'status': 'failed'})
            raise
    
    async def _process_provider(
        self,
        provider: Dict[str, Any],
        pdf_map: Dict[str, str]
    ) -> Dict[str, Any]:
        async with self.semaphore:
            try:
                provider_id = provider['provider_id']
                provider_uuid = provider['id']
                
                logger.info(f"Processing provider {provider_id}")
                
                update_provider(provider_uuid, {'status': 'processing'})
                
                npi_results = {}
                if provider.get('npi'):
                    validation_result = await validation_agent.process({
                        'provider': provider
                    })
                    if validation_result.get('success'):
                        npi_results = validation_result.get('fields', {})
                
                ocr_results = {}
                if provider_id in pdf_map:
                    pdf_path = pdf_map[provider_id]
                    ocr_result = await ocr_agent.process({
                        'pdf_path': pdf_path,
                        'provider_id': provider_id,
                        'provider_uuid': provider_uuid
                    })
                    if ocr_result.get('success'):
                        ocr_results = ocr_result.get('fields', {})
                
                qa_result = await qa_agent.process({
                    'provider_uuid': provider_uuid,
                    'provider': provider,
                    'npi_results': npi_results,
                    'ocr_results': ocr_results
                })
                
                return {
                    'provider_id': provider_id,
                    'success': True,
                    'decision': qa_result.get('overall_decision', 'rejected')
                }
                
            except Exception as e:
                logger.error(f"Error processing provider {provider.get('provider_id')}: {str(e)}")
                return {
                    'provider_id': provider.get('provider_id'),
                    'success': False,
                    'error': str(e),
                    'decision': 'rejected'
                }
    
    async def generate_export(self, job_id: str, export_type: str = 'csv') -> Dict[str, Any]:
        return await directory_agent.process({
            'job_id': job_id,
            'export_type': export_type
        })


orchestrator = Orchestrator()
