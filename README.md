# RAG Application: US Census Household Income Analysis

A Retrieval-Augmented Generation (RAG) application that answers questions about US Census household income trends using semantic search and LLM-powered responses.

## Project Overview

This application demonstrates a complete RAG pipeline that:
1. **Downloads** US Census PDF documents on household income and demographics (2021-2023)
2. **Processes** documents by splitting them into semantic chunks
3. **Embeds** text chunks using sentence-transformers for semantic similarity
4. **Retrieves** relevant documents based on query similarity
5. **Generates** contextual answers using a language model

## Key Features

- 📄 **Multi-document ingestion** from Census PDFs
- 🔍 **Semantic search** using FAISS vector database
- 🧠 **Embedding models** via HuggingFace (sentence-transformers)
- 🤖 **LLM integration** for context-aware responses
- 🔒 **Secure token management** using environment variables
- 📊 **Document metadata tracking** (source file, page numbers)
- ⚡ **Efficient chunking** with overlap for better retrieval

## Architecture

```
User Query
    ↓
Retriever (FAISS Vector Store)
    ↓
Document Retrieval (Top 3 Similar)
    ↓
Context Formatting
    ↓
Prompt Template
    ↓
LLM Invocation
    ↓
Output Parsing
    ↓
Final Answer + Source Documents
```

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Framework | LangChain |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Document Loading | PyPDF |
| Text Splitting | RecursiveCharacterTextSplitter |
| LLM | HuggingFaceHub |
| Environment | Python 3.13, venv |

## Installation

### Prerequisites
- Python 3.13+
- pip package manager

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/RAG_app.git
cd RAG_app
```

2. **Create virtual environment**
```bash
python -m venv rag
rag\Scripts\Activate.ps1  # Windows PowerShell
# or
source rag/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
Create a `.env` file in the project root:
```
HUGGINGFACE_TOKEN=your_token_here
```

Get your token from: https://huggingface.co/settings/tokens

## Usage

### Running the Jupyter Notebook
```bash
jupyter notebook rag-app-local.ipynb
```

The notebook contains 20 cells that walk through the complete pipeline.

### Running the Python Script
```bash
python main.py
```

This executes the RAG pipeline with a predefined query about household income trends.

### Running Tests
```bash
python -m pytest tests/
```

## Project Structure

```
RAG_app/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (NOT in git)
├── .gitignore               # Git ignore rules
├── main.py                  # Main application entry point
├── __init__.py              # Package initialization
├── rag-app-local.ipynb      # Jupyter notebook with 20 cells
│
├── src/                     # Source code
│   ├── __init__.py
│   ├── data_loader.py       # PDF loading and preprocessing
│   ├── embeddings.py        # Embedding model setup
│   ├── vector_store.py      # FAISS vector database
│   ├── retriever.py         # Document retrieval logic
│   ├── llm.py               # LLM interface and invocation
│   └── rag_chain.py         # RAG pipeline orchestration
│
├── tests/                   # Unit tests
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_embeddings.py
│   ├── test_retriever.py
│   └── test_rag_chain.py
│
├── us_census/               # Downloaded PDF files (NOT in git)
│   ├── p70-178.pdf
│   ├── acsbr-017.pdf
│   ├── acsbr-016.pdf
│   └── acsbr-015.pdf
│
└── rag/                     # Virtual environment (NOT in git)
```

## Data

The application uses 4 US Census documents (2022-2023):
- **p70-178.pdf**: Household Income Trends
- **acsbr-017.pdf**: Income and Poverty Statistics
- **acsbr-016.pdf**: American Community Survey Brief
- **acsbr-015.pdf**: Demographic Analysis

All PDFs are automatically downloaded from https://www.census.gov/ on first run.

## Example Usage

```python
from src.rag_chain import RAGChain

# Initialize RAG pipeline
rag = RAGChain()

# Ask a question
query = "What are the trends in median household income across different states between 2021 and 2022?"
result = rag.answer(query)

print(f"Question: {result['query']}")
print(f"Answer: {result['result']}")
print(f"Source Documents: {len(result['source_documents'])}")
```

### Notebook vs `src/` modules

The project provides two ways to run the pipeline:

- **Notebook (`rag-app-local.ipynb`)**: Contains a compact demo implementation including a `run_rag_pipeline(query, retriever, llm, prompt_template)` helper and an inline simplified `HuggingFaceHub` class. This is great for exploration and iterative analysis.
- **Source package (`src/`)**: Contains modular, reusable components (`RAGChain`, `CensusDataLoader`, `EmbeddingModel`, etc.) intended for production or scripting. If you make changes in the notebook that should be reused, copy them into the appropriate `src/` module and run the tests.

Recommendation: treat the notebook as the demo/experimental surface and `src/` as the canonical implementation. If you'd like, I can automatically sync notebook changes (e.g., `run_rag_pipeline`) into `src/` — tell me and I'll do the update.

## Configuration

### Chunking Parameters
- **Chunk size**: 700 characters
- **Chunk overlap**: 50 characters
- **Total chunks**: 200+

### Retrieval Parameters
- **Search type**: Similarity search
- **Top-k documents**: 3
- **Embedding dimension**: 384

### LLM Parameters
- **Model**: gpt2
- **Temperature**: 0.1 (low randomness)
- **Max length**: 500 tokens

## Security

⚠️ **Important**: Never commit sensitive files!

The following are protected by `.gitignore`:
- `.env` - Environment variables and tokens
- `rag/` - Virtual environment
- `us_census/` - Downloaded PDF files (large)
- `__pycache__/` - Python cache

### Best Practices
1. Store all tokens in `.env` file
2. Use environment variables: `os.getenv("VARIABLE_NAME")`
3. Rotate tokens periodically
4. Review `.gitignore` before committing
5. Use personal access tokens with minimal scopes

## Troubleshooting

### Error: "HUGGINGFACE_TOKEN environment variable not set"
**Solution**: Create `.env` file with your token:
```
HUGGINGFACE_TOKEN=hf_xxxxxxxxxxxxx
```

### Error: "PDFs not found"
**Solution**: Ensure PDFs are downloaded to `./us_census/` folder or run Cell 3 in notebook.

### Error: "FAISS library not installed"
**Solution**: 
```bash
pip install faiss-cpu
```

### Error: "No module named '<package>'" (ModuleNotFoundError)
If you see an error like `ModuleNotFoundError: No module named 'langchain_community'` when running `python main.py`, it means required packages are not installed in your current Python environment.

Solution:

1. Activate your virtual environment (if you created one):
```powershell
# Windows PowerShell
rag\Scripts\Activate.ps1
```

2. Install the project dependencies:
```powershell
pip install -r requirements.txt
```

3. If you still get the error, install the missing package individually, for example:
```powershell
pip install langchain-community langchain-huggingface sentence-transformers faiss-cpu python-dotenv
```

4. Re-run the application:
```powershell
python main.py
```

These steps should resolve most `ModuleNotFoundError` issues.

### Slow embedding generation
**Solution**: Embeddings are cached. First run will be slow; subsequent runs are fast.

## Performance Metrics

| Operation | Time | Notes |
|-----------|------|-------|
| PDF Download | ~2-5 min | One-time, depends on internet |
| Document Chunking | ~1 sec | 200+ chunks from 4 PDFs |
| Embedding Generation | ~5 sec | First run (cached after) |
| FAISS Vector Store | ~1 sec | Indexing 200+ chunks |
| Query Processing | ~2 sec | Retrieval + LLM invocation |

## Development

### Adding New Documents
1. Update PDF URLs in `src/data_loader.py`
2. Re-run the pipeline
3. Vector store will automatically rebuild

### Modifying Chunking Strategy
Edit `src/data_loader.py`:
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Increase for larger chunks
    chunk_overlap=100     # Increase for more overlap
)
```

### Changing Embedding Model
Edit `src/embeddings.py`:
```python
model_name = "sentence-transformers/all-mpnet-base-v2"  # Better quality
```

## Limitations

- LLM responses are simplified (demo implementation, not live API)
- Only US Census data on income/demographics
- Chunking optimized for Census document structure
- No persistent storage (vector store recreated each run)

## Future Improvements

- [ ] Persistent vector store with database
- [ ] Multi-language support
- [ ] Live LLM API integration
- [ ] Web interface (FastAPI/Streamlit)
- [ ] Streaming responses
- [ ] Multi-turn conversation history
- [ ] Custom prompt templates
- [ ] Document filtering by date/source

## License

MIT License - See LICENSE file for details

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## Support

For issues or questions:
- Check the Troubleshooting section
- Review Jupyter notebook cells for examples
- Check test files for usage patterns

## References

- [LangChain Documentation](https://python.langchain.com/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [Sentence Transformers](https://www.sbert.net/)
- [US Census Bureau](https://www.census.gov/)
- [RAG Paper](https://arxiv.org/abs/2005.11401)

---

**Last Updated**: December 2024  
**Version**: 1.0  
**Python**: 3.13
