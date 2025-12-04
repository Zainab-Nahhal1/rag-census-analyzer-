"""
Main Entry Point
Run the RAG application
"""

import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Try importing the RAG pipeline; provide a helpful message if dependencies
# are missing (common during fresh setups).
try:
    from src.rag_chain import RAGChain
except ModuleNotFoundError as e:
    print("\n✗ Missing dependency detected:", e)
    print("Please install the required Python packages before running the app:")
    print("  pip install -r requirements.txt")
    print("Or create and activate a virtual environment, then run the install command.")
    sys.exit(1)


def main():
    """Main application entry point"""
    try:
        print("\n🚀 Starting RAG Application for US Census Analysis\n")
        
        # Initialize RAG pipeline
        rag = RAGChain()
        
        # Define a query
        query = "What are the trends in median household income across different states in the United States between 2021 and 2022?"
        
        # Get answer
        result = rag.answer(query)
        
        # Display results
        rag.display_results(result)
        
        print("✓ RAG pipeline execution completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
