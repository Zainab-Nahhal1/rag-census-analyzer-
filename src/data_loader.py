"""
Data Loader Module
Handles PDF downloading and document loading from US Census sources
"""

import os
import urllib.request
from typing import List
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_core.documents import Document


class CensusDataLoader:
    """Load and process US Census PDF documents"""
    
    # Census PDF URLs
    PDF_URLS = [
        "https://www.census.gov/content/dam/Census/library/publications/2022/demo/p70-178.pdf",
        "https://www.census.gov/content/dam/Census/library/publications/2023/acs/acsbr-017.pdf",
        "https://www.census.gov/content/dam/Census/library/publications/2023/acs/acsbr-016.pdf",
        "https://www.census.gov/content/dam/Census/library/publications/2023/acs/acsbr-015.pdf",
    ]
    
    def __init__(self, output_dir: str = "./us_census/"):
        """Initialize data loader with output directory"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def download_pdfs(self) -> None:
        """Download Census PDF files with error handling"""
        for url in self.PDF_URLS:
            self._download_file(url)
    
    def _download_file(self, url: str) -> None:
        """Download a single file with proper headers"""
        file_path = os.path.join(self.output_dir, url.rpartition("/")[2])
        
        if os.path.exists(file_path):
            print(f"✓ File exists: {file_path}")
            return
        
        print(f"⬇ Downloading: {url}")
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        
        try:
            with urllib.request.urlopen(req) as response, open(file_path, 'wb') as out_file:
                out_file.write(response.read())
            print(f"✓ Downloaded: {file_path}")
        except Exception as e:
            print(f"✗ Error downloading {url}: {e}")
    
    def load_documents(self) -> List[Document]:
        """Load all PDF documents from directory"""
        self.download_pdfs()
        
        loader = PyPDFDirectoryLoader(self.output_dir)
        documents = loader.load()
        
        print(f"\n✓ Loaded {len(documents)} documents from {self.output_dir}")
        return documents
    
    def get_document_stats(self, documents: List[Document]) -> dict:
        """Calculate document statistics"""
        if not documents:
            return {}
        
        total_chars = sum(len(doc.page_content) for doc in documents)
        avg_chars = total_chars // len(documents)
        
        return {
            "total_documents": len(documents),
            "total_characters": total_chars,
            "average_chars_per_doc": avg_chars,
            "first_doc_preview": documents[0].page_content[:200]
        }


if __name__ == "__main__":
    loader = CensusDataLoader()
    docs = loader.load_documents()
    stats = loader.get_document_stats(docs)
    print(f"\nDocument Statistics: {stats}")
