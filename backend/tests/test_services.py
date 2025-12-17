import pytest
import asyncio
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from backend.src.services.file_service import FileService


class TestFileService:
    def setup_method(self):
        self.file_service = FileService()
    
    def test_validate_csv_file_valid(self):
        content = b"provider_id,name,npi\n1,John Smith,1234567893"
        result = self.file_service.validate_file("test.csv", content, "csv")
        assert result['valid'] == True
    
    def test_validate_csv_file_wrong_extension(self):
        content = b"some content"
        result = self.file_service.validate_file("test.txt", content, "csv")
        assert result['valid'] == False
    
    def test_validate_file_too_large(self):
        content = b"x" * (11 * 1024 * 1024)
        result = self.file_service.validate_file("test.csv", content, "csv")
        assert result['valid'] == False
    
    def test_validate_pdf_file_valid(self):
        content = b"%PDF-1.4 test content"
        result = self.file_service.validate_file("test.pdf", content, "pdf")
        assert result['valid'] == True
    
    def test_sanitize_filename(self):
        result = self.file_service._sanitize_filename("test<>file.csv")
        assert "<" not in result
        assert ">" not in result
    
    def test_match_pdf_to_provider_found(self):
        provider_ids = ["P00001", "P00002", "P00003"]
        result = self.file_service.match_pdf_to_provider("P00002_credentials.pdf", provider_ids)
        assert result == "P00002"
    
    def test_match_pdf_to_provider_not_found(self):
        provider_ids = ["P00001", "P00002", "P00003"]
        result = self.file_service.match_pdf_to_provider("unknown.pdf", provider_ids)
        assert result is None
    
    def test_parse_csv_content(self):
        content = b"provider_id,name,npi,phone\nP00001,Dr. John Smith,1234567893,555-123-4567\nP00002,Dr. Jane Doe,9876543210,555-987-6543"
        
        providers = self.file_service.parse_csv_content(content)
        
        assert len(providers) == 2
        assert providers[0]['provider_id'] == 'P00001'
        assert providers[0]['name'] == 'Dr. John Smith'
        assert providers[1]['provider_id'] == 'P00002'


class TestNPIServiceMocked:
    def test_npi_lookup_invalid_format(self):
        from backend.src.services.npi_service import NPIService
        service = NPIService()
        
        async def test():
            result = await service.lookup_npi("123")
            return result
        
        result = asyncio.get_event_loop().run_until_complete(test())
        assert result is None
    
    def test_npi_lookup_empty(self):
        from backend.src.services.npi_service import NPIService
        service = NPIService()
        
        async def test():
            result = await service.lookup_npi("")
            return result
        
        result = asyncio.get_event_loop().run_until_complete(test())
        assert result is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
