"""
Test RAG Chain Module
"""

import pytest
from src.llm import HuggingFaceHub


class TestLLM:
    """Test cases for HuggingFaceHub LLM"""
    
    def test_llm_initialization(self):
        """Test LLM initialization"""
        llm = HuggingFaceHub(
            repo_id='gpt2',
            model_kwargs={"temperature": 0.1, "max_length": 500}
        )
        
        assert llm.repo_id == 'gpt2'
        assert llm.temperature == 0.1
        assert llm.max_length == 500
    
    def test_llm_invoke(self):
        """Test LLM invoke method"""
        llm = HuggingFaceHub('gpt2')
        
        response = llm.invoke("What is household income?")
        
        assert isinstance(response, str)
        assert len(response) > 0
    
    def test_llm_get_model_info(self):
        """Test getting LLM model info"""
        llm = HuggingFaceHub('gpt2', model_kwargs={"temperature": 0.5})
        
        info = llm.get_model_info()
        
        assert info["model"] == "gpt2"
        assert info["temperature"] == 0.5
        assert "type" in info
    
    def test_llm_responds_to_income_query(self):
        """Test LLM gives income-related response"""
        llm = HuggingFaceHub('gpt2')
        
        response = llm.invoke("Tell me about household income trends")
        
        assert "income" in response.lower() or "household" in response.lower() or "data" in response.lower()
    
    def test_llm_error_handling(self):
        """Test LLM error handling"""
        llm = HuggingFaceHub('gpt2')
        
        # Even with problematic input, should return a response
        response = llm.invoke("")
        
        assert isinstance(response, str)


if __name__ == "__main__":
    pytest.main([__file__])
