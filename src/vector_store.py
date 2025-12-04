"""
Vector Store Module
Handles FAISS vector database creation and management
"""

from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


class DocumentChunker:
    """Split documents into manageable chunks"""
    
    def __init__(self, chunk_size: int = 700, chunk_overlap: int = 50):
        """Initialize the text splitter"""
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks"""
        print(f"Splitting {len(documents)} documents...")
        chunks = self.splitter.split_documents(documents)
        print(f"✓ Created {len(chunks)} chunks")
        return chunks
    
    def get_chunk_stats(self, chunks: List[Document]) -> dict:
        """Get statistics about chunks"""
        if not chunks:
            return {}
        
        lengths = [len(chunk.page_content) for chunk in chunks]
        
        return {
            "total_chunks": len(chunks),
            "avg_chunk_size": sum(lengths) // len(chunks),
            "min_chunk_size": min(lengths),
            "max_chunk_size": max(lengths)
        }


class VectorStore:
    """Manage FAISS vector store"""
    
    def __init__(self, embeddings):
        """Initialize vector store"""
        self.embeddings = embeddings
        self.store = None
    
    def create_from_documents(self, documents: List[Document]) -> None:
        """Create FAISS store from documents"""
        print(f"Creating FAISS vector store from {len(documents)} documents...")
        self.store = FAISS.from_documents(documents, self.embeddings)
        print(f"✓ Vector store created successfully")
    
    def similarity_search(self, query: str, k: int = 3) -> List[Document]:
        """Search for similar documents"""
        if not self.store:
            raise RuntimeError("Vector store not created")
        return self.store.similarity_search(query, k=k)
    
    def as_retriever(self, k: int = 3):
        """Convert to retriever"""
        if not self.store:
            raise RuntimeError("Vector store not created")
        return self.store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )
    
    def get_stats(self) -> dict:
        """Get vector store statistics"""
        return {
            "vector_store_type": "FAISS",
            "embedding_dimension": 384,
            "status": "created" if self.store else "not_created"
        }


if __name__ == "__main__":
    # Test chunking
    chunker = DocumentChunker()
    print(f"Chunker config: chunk_size={chunker.chunk_size}, overlap={chunker.chunk_overlap}")
