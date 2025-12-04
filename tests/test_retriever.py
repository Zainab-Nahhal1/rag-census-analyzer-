"""
Test Retriever Module
"""

import pytest
from unittest.mock import Mock
from src.retriever import DocumentRetriever


class TestDocumentRetriever:
    """Test cases for DocumentRetriever"""
    
    def test_retriever_initialization(self):
        """Test retriever initialization"""
        mock_vector_store = Mock()
        mock_vector_store.as_retriever.return_value = Mock()
        
        retriever = DocumentRetriever(mock_vector_store, k=3)
        
        assert retriever.k == 3
        assert retriever.retriever is not None
    
    def test_format_documents(self):
        """Test document formatting"""
        mock_vector_store = Mock()
        mock_vector_store.as_retriever.return_value = Mock()
        
        retriever = DocumentRetriever(mock_vector_store)
        
        # Create mock documents
        mock_docs = []
        for i in range(3):
            doc = Mock()
            doc.page_content = f"Content {i}" * 50
            doc.metadata = {
                'source': f'doc{i}.pdf',
                'page': i
            }
            mock_docs.append(doc)
        
        formatted = retriever.format_documents(mock_docs)
        
        assert "Document 1" in formatted
        assert "doc0.pdf" in formatted
        assert "Content 0" in formatted
    
    def test_get_stats(self):
        """Test getting retriever stats"""
        mock_vector_store = Mock()
        mock_vector_store.as_retriever.return_value = Mock()
        
        retriever = DocumentRetriever(mock_vector_store, k=5)
        stats = retriever.get_stats()
        
        assert stats["retriever_type"] == "FAISS Similarity Search"
        assert stats["top_k"] == 5
        assert stats["search_type"] == "similarity"


if __name__ == "__main__":
    pytest.main([__file__])
