"""
RAG Chain Module
Orchestrates the complete Retrieval-Augmented Generation pipeline
"""

import traceback
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from src.data_loader import CensusDataLoader
from src.embeddings import EmbeddingModel
from src.vector_store import DocumentChunker, VectorStore
from src.retriever import DocumentRetriever
from src.llm import HuggingFaceHub


class RAGChain:
    """Complete Retrieval-Augmented Generation pipeline"""
    
    PROMPT_TEMPLATE = """Use the following pieces of context to answer the question at the end. Please follow these rules:
1. If you don't know the answer, don't make up an answer. Say "I can't find the answer in the documents."
2. Keep your answer to maximum 5 sentences.
3. Base your answer only on the provided context.

Context:
{context}

Question: {question}

Helpful Answer:"""
    
    def __init__(self):
        """Initialize the RAG chain"""
        print("\n" + "="*80)
        print("Initializing RAG Chain Pipeline")
        print("="*80 + "\n")
        
        self.data_loader = None
        self.embeddings = None
        self.vector_store = None
        self.retriever = None
        self.llm = None
        self.chain = None
        self.prompt = None
        
        self._initialize_pipeline()
    
    def _initialize_pipeline(self):
        """Initialize all pipeline components"""
        try:
            # Step 1: Load and chunk documents
            print("[1/6] Loading Census documents...")
            self.data_loader = CensusDataLoader()
            documents = self.data_loader.load_documents()
            
            # Step 2: Embed documents
            print("\n[2/6] Loading embedding model...")
            self.embeddings = EmbeddingModel()
            
            # Step 3: Split documents
            print("\n[3/6] Splitting documents into chunks...")
            chunker = DocumentChunker(chunk_size=700, chunk_overlap=50)
            chunks = chunker.split_documents(documents)
            stats = chunker.get_chunk_stats(chunks)
            print(f"Chunk stats: {stats}")
            
            # Step 4: Create vector store
            print("\n[4/6] Creating FAISS vector store...")
            self.vector_store = VectorStore(self.embeddings.embeddings)
            self.vector_store.create_from_documents(chunks)
            
            # Step 5: Create retriever
            print("\n[5/6] Setting up retriever...")
            self.retriever = DocumentRetriever(self.vector_store, k=3)
            
            # Step 6: Initialize LLM
            print("\n[6/6] Initializing LLM...")
            self.llm = HuggingFaceHub(
                repo_id='gpt2',
                model_kwargs={"temperature": 0.1, "max_length": 500}
            )
            
            # Setup prompt template
            self.prompt = PromptTemplate(
                template=self.PROMPT_TEMPLATE,
                input_variables=["context", "question"]
            )
            
            # Build the chain
            self._build_chain()
            
            print("\n" + "="*80)
            print("✓ RAG Chain initialized successfully!")
            print("="*80 + "\n")
        
        except Exception as e:
            print(f"\n✗ Error initializing RAG chain: {e}")
            traceback.print_exc()
            raise
    
    def _build_chain(self):
        """Build the LangChain pipeline"""
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        def invoke_with_error_handling(prompt_obj):
            try:
                if hasattr(prompt_obj, 'text'):
                    prompt_text = prompt_obj.text
                else:
                    prompt_text = str(prompt_obj)
                
                response = self.llm.invoke(prompt_text)
                return response if response else "I could not generate a response."
            except Exception as e:
                error_msg = f"Error in chain: {str(e)}\n{traceback.format_exc()}"
                print(error_msg)
                return error_msg
        
        self.chain = (
            {"context": self.retriever.retriever | format_docs, "question": RunnablePassthrough()}
            | self.prompt
            | invoke_with_error_handling
            | StrOutputParser()
        )
    
    def answer(self, query: str) -> dict:
        """Answer a question using the RAG pipeline"""
        print("\n" + "="*80)
        print(f"Query: {query}")
        print("="*80 + "\n")
        
        try:
            # Invoke the chain
            answer = self.chain.invoke(query)
            
            # Get source documents
            source_documents = self.retriever.retrieve(query)
            
            result = {
                "query": query,
                "result": answer,
                "source_documents": source_documents,
                "num_sources": len(source_documents)
            }
            
            return result
        
        except Exception as e:
            print(f"✗ Error answering query: {e}")
            traceback.print_exc()
            return {
                "query": query,
                "result": f"Error: {str(e)}",
                "source_documents": [],
                "num_sources": 0
            }
    
    def display_results(self, result: dict) -> None:
        """Display results in a formatted way"""
        print("\n" + "="*80)
        print("RAG PIPELINE RESULTS")
        print("="*80)
        
        print(f"\n❓ Question:\n{result['query']}\n")
        print(f"💬 Answer:\n{result['result']}\n")
        
        print(f"📄 Source Documents ({result['num_sources']}):")
        print("-"*80)
        
        for i, doc in enumerate(result['source_documents'], 1):
            metadata = doc.metadata
            source = metadata.get('source', 'Unknown')
            page = metadata.get('page', '?')
            
            print(f"\nDocument #{i}:")
            print(f"  Source: {source}")
            print(f"  Page: {page}")
            
            content_preview = doc.page_content[:300] + "..." if len(doc.page_content) > 300 else doc.page_content
            print(f"  Content: {content_preview}\n")
        
        print("="*80 + "\n")


if __name__ == "__main__":
    # Initialize and test the RAG chain
    rag = RAGChain()
    
    query = "What are the trends in median household income across different states between 2021 and 2022?"
    result = rag.answer(query)
    rag.display_results(result)


def run_rag_pipeline(query: str, retriever, llm, prompt_template) -> dict:
    """Lightweight pipeline helper (matches the notebook helper).

    Parameters:
    - query: user question string
    - retriever: a LangChain retriever (expects `.invoke(query)` or `.retrieve(query)`)
    - llm: object with `.invoke(prompt_text)` method
    - prompt_template: either a `PromptTemplate` or a string template supporting `.format(context=context, question=query)`

    Returns a result dict with keys: `query`, `result`, `source_documents`.
    """
    # Step 1: retrieve docs (try multiple common interfaces)
    try:
        relevant_docs = retriever.invoke(query)
    except Exception:
        # fallback to `retrieve` method
        try:
            relevant_docs = retriever.retrieve(query)
        except Exception:
            relevant_docs = []

    # Step 2: format
    context = "\n\n".join(doc.page_content for doc in relevant_docs)

    # Step 3: build prompt text
    try:
        prompt_text = prompt_template.format(context=context, question=query)
    except Exception:
        # If prompt_template is a LangChain PromptTemplate
        try:
            prompt_text = prompt_template.format(context=context, question=query)
        except Exception:
            prompt_text = f"{context}\n\nQuestion: {query}\n\nAnswer:"

    # Step 4: invoke LLM
    answer = llm.invoke(prompt_text)

    return {
        "query": query,
        "result": answer,
        "source_documents": relevant_docs
    }
