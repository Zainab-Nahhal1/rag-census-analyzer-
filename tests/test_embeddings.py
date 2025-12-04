"""
Test Embeddings Module
"""

import pytest
from src.embeddings import EmbeddingModel


class TestEmbeddingModel:
    """Test cases for EmbeddingModel"""
    
    def test_model_initialization(self):
        """Test embedding model initialization"""
        model = EmbeddingModel()
        assert model.embeddings is not None
        assert model.model_name == EmbeddingModel.DEFAULT_MODEL
    
    def test_embed_query(self):
        """Test query embedding generation"""
        model = EmbeddingModel()
        embedding = model.embed_query("test query")
        
        assert embedding is not None
        assert len(embedding) == 384  # MiniLM-L6-v2 dimension
        assert isinstance(embedding, list)
    
    def test_get_model_info(self):
        """Test getting model information"""
        model = EmbeddingModel()
        info = model.get_model_info()
        
        assert "model_name" in info
        assert "embedding_dimension" in info
        assert info["embedding_dimension"] == 384
        assert info["device"] == "cpu"
    
    def test_different_queries_different_embeddings(self):
        """Test that different queries produce different embeddings"""
        model = EmbeddingModel()
        
        emb1 = model.embed_query("household income")
        emb2 = model.embed_query("census data")
        
        assert emb1 != emb2
    
    def test_same_query_same_embedding(self):
        """Test that same query produces same embedding"""
        model = EmbeddingModel()
        
        emb1 = model.embed_query("test")
        emb2 = model.embed_query("test")
        
        assert emb1 == emb2


if __name__ == "__main__":
    pytest.main([__file__])
