"""
Embeddings Module
Handles text embedding generation using HuggingFace models
"""

from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingModel:
    """Wrapper for HuggingFace embeddings"""
    
    DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
    
    def __init__(self, model_name: str = None):
        """Initialize embedding model"""
        self.model_name = model_name or self.DEFAULT_MODEL
        self.embeddings = None
        self._load_model()
    
    def _load_model(self):
        """Load the embedding model"""
        print(f"Loading embedding model: {self.model_name}")
        self.embeddings = HuggingFaceEmbeddings(
            model_name=self.model_name,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
        print(f"✓ Embedding model loaded successfully")
    
    def embed_query(self, query: str) -> list:
        """Generate embedding for a query"""
        if not self.embeddings:
            raise RuntimeError("Embedding model not loaded")
        return self.embeddings.embed_query(query)
    
    def embed_documents(self, texts: list) -> list:
        """Generate embeddings for multiple documents"""
        if not self.embeddings:
            raise RuntimeError("Embedding model not loaded")
        return self.embeddings.embed_documents(texts)
    
    def get_model_info(self) -> dict:
        """Get information about the current model"""
        return {
            "model_name": self.model_name,
            "embedding_dimension": len(self.embed_query("test")),
            "device": "cpu"
        }


if __name__ == "__main__":
    model = EmbeddingModel()
    info = model.get_model_info()
    print(f"\nModel Info: {info}")
    
    # Test embedding
    test_embedding = model.embed_query("Hello world!")
    print(f"First 10 dimensions: {test_embedding[:10]}")
