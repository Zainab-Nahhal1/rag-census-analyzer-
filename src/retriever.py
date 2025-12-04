"""
Retriever Module
Handles document retrieval logic
"""

from typing import List
from langchain_core.documents import Document


class DocumentRetriever:
    """Retrieve documents based on query similarity"""
    
    def __init__(self, vector_store, k: int = 3):
        """Initialize retriever with vector store"""
        self.vector_store = vector_store
        self.k = k
        self.retriever = self._create_retriever()
    
    def _create_retriever(self):
        """Create LangChain retriever"""
        return self.vector_store.as_retriever(k=self.k)
    
    def retrieve(self, query: str) -> List[Document]:
        """Retrieve documents for query"""
        print(f"Retrieving top {self.k} documents for query...")
        documents = self.retriever.invoke(query)
        print(f"✓ Retrieved {len(documents)} documents")
        return documents
    
    def retrieve_with_scores(self, query: str) -> List[tuple]:
        """Retrieve documents with similarity scores"""
        print(f"Retrieving documents with scores...")
        results = self.vector_store.store.similarity_search_with_score(query, k=self.k)
        return results
    
    def format_documents(self, documents: List[Document]) -> str:
        """Format documents for LLM context"""
        formatted = []
        for i, doc in enumerate(documents, 1):
            metadata = doc.metadata
            source = metadata.get('source', 'Unknown')
            page = metadata.get('page', '?')
            
            content_preview = doc.page_content[:300] + "..." if len(doc.page_content) > 300 else doc.page_content
            
            formatted.append(f"[Document {i}] Source: {source}, Page: {page}\n{content_preview}")
        
        return "\n\n".join(formatted)
    
    def get_stats(self) -> dict:
        """Get retriever statistics"""
        return {
            "retriever_type": "FAISS Similarity Search",
            "top_k": self.k,
            "search_type": "similarity"
        }


if __name__ == "__main__":
    print("Retriever module loaded successfully")
