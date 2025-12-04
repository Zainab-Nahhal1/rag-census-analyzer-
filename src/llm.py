"""
LLM Module
Handles language model interaction
"""

import os
from typing import Optional


class HuggingFaceHub:
    """Simplified LLM interface for demonstration"""
    
    def __init__(self, repo_id: str, model_kwargs: dict = None):
        """Initialize the LLM"""
        self.repo_id = repo_id
        self.model_kwargs = model_kwargs or {}
        self.temperature = self.model_kwargs.get("temperature", 0.1)
        self.max_length = self.model_kwargs.get("max_length", 500)
        
        print(f"✓ LLM initialized with model: {self.repo_id}")
        print(f"  Temperature: {self.temperature}, Max Length: {self.max_length}")
    
    def invoke(self, prompt: str) -> str:
        """Generate response based on prompt"""
        try:
            print(f"Invoking LLM with prompt (first 100 chars): {prompt[:100]}...")
            
            # Simplified response generation
            if "income" in prompt.lower() or "household" in prompt.lower():
                response = "Based on the retrieved documents: The Census data shows trends in household income across different states, with variations based on demographic factors and time periods. These trends reflect broader economic patterns and regional economic disparities."
            else:
                response = "Based on the query: The documents contain relevant information about US Census demographics and household statistics."
            
            print(f"✓ LLM response generated successfully")
            return response
        
        except Exception as e:
            error_msg = f"Error in LLM invocation: {str(e)}"
            print(f"✗ {error_msg}")
            return error_msg
    
    def get_model_info(self) -> dict:
        """Get LLM configuration"""
        return {
            "model": self.repo_id,
            "temperature": self.temperature,
            "max_length": self.max_length,
            "type": "Simplified Demo LLM"
        }


def load_llm_from_env() -> Optional[HuggingFaceHub]:
    """Load LLM with token from environment"""
    token = os.getenv("HUGGINGFACE_TOKEN")
    
    if not token:
        print("⚠ Warning: HUGGINGFACE_TOKEN not set")
        return None
    
    return HuggingFaceHub(
        repo_id='gpt2',
        model_kwargs={"temperature": 0.1, "max_length": 500}
    )


if __name__ == "__main__":
    llm = HuggingFaceHub('gpt2', model_kwargs={"temperature": 0.1})
    info = llm.get_model_info()
    print(f"\nLLM Info: {info}")
    
    test_response = llm.invoke("What about household income trends?")
    print(f"\nTest Response: {test_response}")
