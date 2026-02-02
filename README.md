# RAG Learning Project

A hands-on, notebook-based tutorial for learning Retrieval Augmented Generation (RAG) from scratch.

## What You'll Learn

This project teaches you RAG through 4 progressive Jupyter notebooks:

1. **Document Loading & Preprocessing** - Extract and clean text from PDFs
2. **Text Chunking Strategies** - Split documents for optimal retrieval
3. **Embeddings & Vector Stores** - Create semantic search capabilities
4. **Complete RAG Pipeline** - Build an end-to-end Q&A system 

## Prerequisites

- Python 3.8+
- Basic understanding of Python and ML concepts
- OpenAI or Anthropic API key (for final notebook)

## Quick Start

### 1. Clone and Setup

```bash
cd RAG
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Set Up API Keys (for Notebook 4)

Create a `.env` file in the project root:

```bash
# Choose one
OPENAI_API_KEY=your_openai_key_here
# OR
ANTHROPIC_API_KEY=your_anthropic_key_here
```

### 3. Launch Jupyter

```bash
jupyter notebook
```

Navigate to `notebooks/` and start with `01_document_loading_and_preprocessing.ipynb`.

## Project Structure

```
RAG/
├── data/                           # Your PDFs and processed data
│   ├── Complete_RAG_Guide_80_Pages.pdf
│   ├── Complete_RAG_Guide.pdf
│   ├── cleaned_documents.pkl       # Generated in Notebook 1
│   ├── final_chunks.pkl            # Generated in Notebook 2
│   ├── chroma_db/                  # Generated in Notebook 3
│   └── faiss_index/                # Generated in Notebook 3
├── notebooks/                      # Learning notebooks
│   ├── 01_document_loading_and_preprocessing.ipynb
│   ├── 02_text_chunking_strategies.ipynb
│   ├── 03_embeddings_and_vector_stores.ipynb
│   └── 04_complete_rag_pipeline.ipynb
├── src/                           # Reusable code
│   └── app.py                     # Streamlit web app (generated in Notebook 4)
├── requirements.txt               # Python dependencies
├── .env                          # API keys (you create this)
└── README.md                     # This file
```

## Learning Path

### Notebook 1: Document Loading (30 min)
- Load PDFs with pypdf and LangChain
- Clean and preprocess text
- Analyze document statistics
- Visualize page length distributions

**Key Learning**: Quality preprocessing is the foundation of good RAG.

### Notebook 2: Text Chunking (45 min)
- Compare chunking strategies (character, recursive, token-based)
- Experiment with chunk sizes and overlap
- Understand tradeoffs between precision and context
- Create optimized chunks for RAG

**Key Learning**: Chunking strategy dramatically affects retrieval quality.

### Notebook 3: Embeddings & Vector Stores (60 min)
- Understand embeddings and semantic similarity
- Create embeddings with Sentence Transformers
- Build vector databases (ChromaDB, FAISS)
- Perform similarity search
- Compare search algorithms (similarity vs MMR)

**Key Learning**: Embeddings enable semantic search, not just keyword matching.

### Notebook 4: Complete RAG Pipeline (60 min)
- Integrate retrieval with LLM generation
- Engineer prompts for better answers
- Add conversation memory
- Evaluate RAG performance
- Deploy a simple web interface

**Key Learning**: RAG combines the best of retrieval and generation.

## Technology Stack

- **Document Processing**: pypdf, LangChain
- **Embeddings**: Sentence Transformers, OpenAI
- **Vector Stores**: ChromaDB, FAISS
- **LLMs**: OpenAI GPT, Anthropic Claude
- **Framework**: LangChain
- **Visualization**: Matplotlib, Seaborn

## Common Issues

### Import Errors
```bash
pip install --upgrade langchain langchain-community langchain-openai
```

### ChromaDB Errors
```bash
pip install --upgrade chromadb
```

### FAISS Installation
```bash
# CPU version
pip install faiss-cpu

# GPU version (if you have CUDA)
pip install faiss-gpu
```

### API Rate Limits
- Start with gpt-3.5-turbo (cheaper, faster)
- Use smaller test datasets while learning
- Implement caching for repeated queries

## Extending This Project

Once you complete the notebooks, try:

1. **Use Your Own Documents**
   - Replace PDFs in `data/` folder
   - Re-run notebooks with your content

2. **Advanced RAG Techniques**
   - Multi-query retrieval
   - Parent document retrieval
   - Self-querying retrieval
   - Hypothetical Document Embeddings (HyDE)

3. **Production Improvements**
   - Add error handling
   - Implement caching
   - Set up monitoring
   - Add user authentication

4. **Deploy Your RAG App**
   - Use the Streamlit app in `src/app.py`
   - Deploy to Streamlit Cloud, Hugging Face Spaces, or Railway
   - Add more features (chat history, file upload, etc.)

## Learning Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Pinecone RAG Guide](https://www.pinecone.io/learn/retrieval-augmented-generation/)
- [OpenAI Embeddings Guide](https://platform.openai.com/docs/guides/embeddings)
- [RAG Papers on arXiv](https://arxiv.org/abs/2005.11401)

## Troubleshooting

**Q: "No module named 'langchain'"**
A: Run `pip install -r requirements.txt`

**Q: "API key not found"**
A: Create a `.env` file with your API key

**Q: "FAISS deserialization error"**
A: Use `allow_dangerous_deserialization=True` when loading FAISS

**Q: "Out of memory"**
A: Reduce chunk size or process fewer documents

## Cost Estimates

- **Free**: Notebooks 1-3 (local models only)
- **Paid**: Notebook 4 requires LLM API
  - GPT-3.5-turbo: ~$0.001 per query
  - GPT-4: ~$0.03 per query
  - Claude Sonnet: ~$0.003 per query

Budget: $5-10 is plenty for learning all notebooks.

## Next Steps After This Project

1. **Read the RAG Papers**
   - Original RAG paper
   - REALM, RETRO, Atlas
   - Recent improvements

2. **Build Production RAG**
   - Add monitoring (LangSmith, TruLens)
   - Implement evaluation (RAGAS)
   - Use production vector DBs (Pinecone, Weaviate)

3. **Explore Advanced Topics**
   - Multi-modal RAG (text + images)
   - Code RAG (for documentation)
   - Graph RAG (knowledge graphs)
   - Agentic RAG (with tool use)

4. **Contribute**
   - Improve these notebooks
   - Add new examples
   - Share your learnings

## License

MIT License - feel free to use for learning and teaching!

## Acknowledgments

Built with:
- LangChain for RAG framework
- Sentence Transformers for embeddings
- ChromaDB and FAISS for vector storage
- OpenAI/Anthropic for LLMs

---

**Happy Learning! 🚀**

Questions? Open an issue or reach out to the community.
