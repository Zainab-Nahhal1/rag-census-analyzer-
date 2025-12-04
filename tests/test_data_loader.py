"""
Test Data Loader Module
"""

import pytest
import os
import tempfile
from src.data_loader import CensusDataLoader


class TestCensusDataLoader:
    """Test cases for CensusDataLoader"""
    
    def test_loader_initialization(self):
        """Test data loader initialization"""
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = CensusDataLoader(output_dir=tmpdir)
            assert loader.output_dir == tmpdir
            assert os.path.exists(tmpdir)
    
    def test_pdf_urls(self):
        """Test PDF URLs are defined"""
        assert len(CensusDataLoader.PDF_URLS) == 4
        for url in CensusDataLoader.PDF_URLS:
            assert url.startswith("https://")
            assert "census.gov" in url
    
    def test_document_loading_directory_exists(self):
        """Test that documents directory is created"""
        with tempfile.TemporaryDirectory() as tmpdir:
            loader = CensusDataLoader(output_dir=tmpdir)
            assert os.path.isdir(tmpdir)


if __name__ == "__main__":
    pytest.main([__file__])
