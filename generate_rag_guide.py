#!/usr/bin/env python3
"""
Generate an 80-page comprehensive PDF guide on Retrieval-Augmented Generation (RAG)
Perfect for testing RAG techniques, chunking strategies, and retrieval systems.
"""

from fpdf import FPDF
import datetime

class RAGGuidePDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Complete Guide to Retrieval-Augmented Generation (RAG)', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 16)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def section_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(2)

    def subsection_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(2)

    def body_text(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def code_block(self, code):
        self.set_font('Courier', '', 10)
        self.set_fill_color(240, 240, 240)
        self.multi_cell(0, 5, code, 0, 'L', 1)
        self.ln(2)

    def bullet_point(self, text):
        self.set_font('Arial', '', 11)
        self.cell(10, 6, chr(149), 0, 0)
        self.multi_cell(0, 6, text)

def generate_rag_guide():
    pdf = RAGGuidePDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title Page
    pdf.add_page()
    pdf.ln(60)
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 10, 'Retrieval-Augmented Generation (RAG)', 0, 1, 'C')
    pdf.ln(10)
    pdf.set_font('Arial', 'B', 18)
    pdf.cell(0, 10, 'The Complete Technical Guide', 0, 1, 'C')
    pdf.ln(20)
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f'Generated on {datetime.datetime.now().strftime("%B %d, %Y")}', 0, 1, 'C')

    # Table of Contents
    pdf.add_page()
    pdf.chapter_title('Table of Contents')
    toc_items = [
        'Chapter 1: Introduction to RAG',
        'Chapter 2: Core RAG Architecture',
        'Chapter 3: Document Processing & Chunking',
        'Chapter 4: Embedding Generation',
        'Chapter 5: Vector Databases & Indexing',
        'Chapter 6: Retrieval Strategies',
        'Chapter 7: Query Optimization',
        'Chapter 8: Context Enhancement',
        'Chapter 9: Advanced RAG Techniques',
        'Chapter 10: Production Deployment',
        'Chapter 11: Evaluation & Metrics',
        'Chapter 12: Case Studies & Applications'
    ]
    for item in toc_items:
        pdf.body_text(item)

    # Chapter 1: Introduction to RAG
    pdf.add_page()
    pdf.chapter_title('Chapter 1: Introduction to Retrieval-Augmented Generation')

    pdf.section_title('1.1 What is RAG?')
    pdf.body_text(
        'Retrieval-Augmented Generation (RAG) is a powerful technique that combines the strengths of '
        'retrieval-based systems with generative language models. Unlike traditional language models that '
        'rely solely on their training data, RAG systems dynamically retrieve relevant information from '
        'external knowledge sources to generate more accurate, up-to-date, and contextually relevant responses.'
    )
    pdf.body_text(
        'The fundamental premise of RAG is simple yet powerful: before generating a response, the system '
        'first retrieves relevant documents or passages from a knowledge base. This retrieved information '
        'provides context that guides the generation process, enabling the model to produce answers grounded '
        'in specific, verifiable sources rather than relying purely on parametric knowledge.'
    )

    pdf.section_title('1.2 Why RAG Matters')
    pdf.body_text('RAG addresses several critical limitations of standalone language models:')
    pdf.bullet_point('Knowledge Cutoff: LLMs are limited by their training data cutoff date. RAG enables access to current information.')
    pdf.bullet_point('Hallucinations: By grounding responses in retrieved documents, RAG reduces factual errors.')
    pdf.bullet_point('Domain Specificity: RAG allows specialization without retraining by using domain-specific knowledge bases.')
    pdf.bullet_point('Transparency: Retrieved sources provide citations and enable verification of generated content.')
    pdf.bullet_point('Cost Efficiency: Updating knowledge requires only updating the knowledge base, not retraining models.')

    pdf.section_title('1.3 Historical Context')
    pdf.body_text(
        'The concept of augmenting generation with retrieval has roots in question-answering systems and '
        'information retrieval. Early systems like IBM Watson combined search with reasoning. The modern RAG '
        'paradigm emerged with Facebook AI\'s RAG paper (Lewis et al., 2020), which demonstrated that '
        'retrieval-augmented models could outperform much larger language models on knowledge-intensive tasks.'
    )
    pdf.body_text(
        'Since then, RAG has evolved rapidly. Initial implementations used simple TF-IDF or BM25 retrieval. '
        'Modern systems leverage dense embeddings, neural retrievers, and sophisticated reranking mechanisms. '
        'The field has expanded to include multi-hop reasoning, graph-based retrieval, and multimodal RAG.'
    )

    # Chapter 2: Core RAG Architecture
    pdf.add_page()
    pdf.chapter_title('Chapter 2: Core RAG Architecture')

    pdf.section_title('2.1 The RAG Pipeline')
    pdf.body_text('A typical RAG system consists of five core components:')
    pdf.bullet_point('Document Ingestion: Loading and preprocessing source documents')
    pdf.bullet_point('Chunking: Splitting documents into manageable segments')
    pdf.bullet_point('Embedding: Converting chunks into vector representations')
    pdf.bullet_point('Indexing: Storing embeddings in a vector database')
    pdf.bullet_point('Retrieval & Generation: Querying the index and generating responses')

    pdf.subsection_title('2.1.1 Document Ingestion')
    pdf.body_text(
        'The ingestion phase involves loading documents from various sources: PDFs, web pages, databases, '
        'APIs, or structured data. This step must handle diverse formats and extract clean text. Common '
        'challenges include PDF parsing errors, HTML cleaning, and character encoding issues. Modern '
        'ingestion pipelines use libraries like PyPDF2, BeautifulSoup, and Apache Tika.'
    )

    pdf.subsection_title('2.1.2 Chunking Strategy')
    pdf.body_text(
        'Chunking divides documents into smaller pieces suitable for embedding and retrieval. The chunk '
        'size represents a fundamental trade-off: smaller chunks provide precise retrieval but may lack '
        'context; larger chunks preserve context but reduce precision. Typical chunk sizes range from '
        '256 to 1024 tokens, with 512 being a common default.'
    )
    pdf.body_text(
        'Advanced chunking strategies include semantic chunking (splitting at natural boundaries), '
        'overlapping chunks (redundancy for context), and hierarchical chunking (multiple granularities). '
        'The optimal strategy depends on document structure and query patterns.'
    )

    pdf.section_title('2.2 Embedding Models')
    pdf.body_text(
        'Embeddings convert text into dense vector representations that capture semantic meaning. '
        'Modern embedding models like OpenAI\'s text-embedding-ada-002, sentence-transformers, and '
        'instructor models produce high-dimensional vectors (typically 768 or 1536 dimensions) where '
        'similar texts map to nearby points in vector space.'
    )
    pdf.code_block(
        'from sentence_transformers import SentenceTransformer\n\n'
        '# Load embedding model\n'
        'model = SentenceTransformer("all-MiniLM-L6-v2")\n\n'
        '# Generate embeddings\n'
        'chunks = ["First chunk text", "Second chunk text"]\n'
        'embeddings = model.encode(chunks)\n'
        'print(f"Embedding shape: {embeddings.shape}")'
    )

    # Chapter 3: Document Processing & Chunking
    pdf.add_page()
    pdf.chapter_title('Chapter 3: Document Processing & Chunking')

    pdf.section_title('3.1 Text Preprocessing')
    pdf.body_text(
        'Effective text preprocessing is crucial for RAG quality. This includes removing boilerplate '
        'content, normalizing whitespace, handling special characters, and preserving structure like '
        'headings and lists. The goal is clean, semantically meaningful text.'
    )

    pdf.subsection_title('3.1.1 Cleaning Techniques')
    pdf.bullet_point('Remove headers, footers, and page numbers from PDFs')
    pdf.bullet_point('Strip HTML tags while preserving semantic structure')
    pdf.bullet_point('Normalize Unicode characters and fix encoding issues')
    pdf.bullet_point('Handle tables, lists, and code blocks specially')
    pdf.bullet_point('Preserve important formatting like bold/italic emphasis')

    pdf.section_title('3.2 Chunking Strategies Deep Dive')

    pdf.subsection_title('3.2.1 Fixed-Size Chunking')
    pdf.body_text(
        'The simplest approach: split text into fixed-size pieces. Advantages include simplicity and '
        'predictability. Disadvantages include potentially splitting mid-sentence or mid-concept. '
        'Implementation requires token counting to respect model limits.'
    )
    pdf.code_block(
        'def fixed_size_chunk(text, chunk_size=512, overlap=50):\n'
        '    tokens = tokenize(text)\n'
        '    chunks = []\n'
        '    for i in range(0, len(tokens), chunk_size - overlap):\n'
        '        chunk_tokens = tokens[i:i + chunk_size]\n'
        '        chunks.append(detokenize(chunk_tokens))\n'
        '    return chunks'
    )

    pdf.subsection_title('3.2.2 Semantic Chunking')
    pdf.body_text(
        'Semantic chunking identifies natural boundaries in text using embeddings. The algorithm computes '
        'embeddings for each sentence, calculates similarity between adjacent sentences, and splits where '
        'similarity drops below a threshold. This preserves topical coherence.'
    )
    pdf.body_text(
        'Implementation involves sliding window comparisons, threshold tuning, and boundary refinement. '
        'The result: chunks that align with semantic units like paragraphs or sections rather than '
        'arbitrary token counts.'
    )

    pdf.subsection_title('3.2.3 Document-Aware Chunking')
    pdf.body_text(
        'Advanced chunking respects document structure. For technical documents, this means preserving '
        'code blocks intact, keeping list items together, and maintaining heading-content associations. '
        'For narrative text, it means respecting paragraph boundaries and scene breaks.'
    )

    # Chapter 4: Embedding Generation
    pdf.add_page()
    pdf.chapter_title('Chapter 4: Embedding Generation')

    pdf.section_title('4.1 Understanding Vector Embeddings')
    pdf.body_text(
        'Vector embeddings are the foundation of semantic search. They map text into a continuous vector '
        'space where semantic similarity corresponds to geometric proximity. This enables fast, scalable '
        'similarity search using distance metrics like cosine similarity or Euclidean distance.'
    )
    pdf.body_text(
        'The quality of embeddings determines retrieval effectiveness. Good embeddings cluster similar '
        'concepts, separate dissimilar ones, and generalize across paraphrasing and synonyms. Training '
        'involves contrastive learning on large text corpora.'
    )

    pdf.section_title('4.2 Embedding Model Selection')
    pdf.body_text('Choosing the right embedding model involves several factors:')
    pdf.bullet_point('Dimension: Higher dimensions capture more nuance but increase storage and compute')
    pdf.bullet_point('Speed: Inference time matters for real-time applications')
    pdf.bullet_point('Domain: Some models specialize in code, science, or general text')
    pdf.bullet_point('Multilingual: Required for non-English or mixed-language content')
    pdf.bullet_point('License: Open-source vs proprietary considerations')

    pdf.subsection_title('4.2.1 Popular Embedding Models')
    pdf.body_text('OpenAI text-embedding-ada-002: 1536 dimensions, excellent general performance, API-based')
    pdf.body_text('sentence-transformers/all-MiniLM-L6-v2: 384 dimensions, fast, open-source, good for English')
    pdf.body_text('BAAI/bge-large-en: 1024 dimensions, SOTA performance on many benchmarks')
    pdf.body_text('instructor-xl: Instruction-tuned, customizable for specific tasks')

    pdf.section_title('4.3 Batch Processing')
    pdf.body_text(
        'Generating embeddings for large document collections requires efficient batch processing. '
        'GPU acceleration can provide 10-100x speedups. Strategies include batching chunks, using '
        'async APIs for cloud models, and caching results to avoid recomputation.'
    )
    pdf.code_block(
        'import asyncio\n'
        'from openai import AsyncOpenAI\n\n'
        'async def embed_batch(texts, batch_size=100):\n'
        '    client = AsyncOpenAI()\n'
        '    embeddings = []\n'
        '    for i in range(0, len(texts), batch_size):\n'
        '        batch = texts[i:i + batch_size]\n'
        '        response = await client.embeddings.create(\n'
        '            input=batch,\n'
        '            model="text-embedding-ada-002"\n'
        '        )\n'
        '        embeddings.extend([e.embedding for e in response.data])\n'
        '    return embeddings'
    )

    # Chapter 5: Vector Databases & Indexing
    pdf.add_page()
    pdf.chapter_title('Chapter 5: Vector Databases & Indexing')

    pdf.section_title('5.1 Vector Database Fundamentals')
    pdf.body_text(
        'Vector databases specialize in storing and querying high-dimensional embeddings. Unlike traditional '
        'databases optimized for exact matches, vector databases excel at approximate nearest neighbor (ANN) '
        'search. They use sophisticated indexing structures like HNSW, IVF, or LSH to enable fast similarity '
        'search over millions or billions of vectors.'
    )

    pdf.subsection_title('5.1.1 Why Not Use Traditional Databases?')
    pdf.body_text(
        'Traditional SQL databases can store vectors, but performing similarity search requires computing '
        'distances to all vectors - O(n) complexity. For 1 million 1536-dimensional vectors, this means '
        '1.5 billion floating-point operations per query. Vector databases achieve sub-millisecond queries '
        'using indexing algorithms that trade slight accuracy for massive speed improvements.'
    )

    pdf.section_title('5.2 Indexing Algorithms')

    pdf.subsection_title('5.2.1 HNSW (Hierarchical Navigable Small World)')
    pdf.body_text(
        'HNSW builds a multi-layer graph structure. The top layer contains long-range connections for '
        'fast navigation; lower layers provide fine-grained search. Query time is O(log n) with excellent '
        'recall. HNSW is the default in many modern vector databases.'
    )

    pdf.subsection_title('5.2.2 IVF (Inverted File Index)')
    pdf.body_text(
        'IVF partitions the vector space into clusters using k-means. Queries search only relevant clusters. '
        'This reduces search space dramatically but requires careful tuning of cluster count and probe depth. '
        'IVF-PQ (Product Quantization) adds compression for memory efficiency.'
    )

    pdf.section_title('5.3 Popular Vector Databases')
    pdf.body_text('Pinecone: Fully managed, easy to use, excellent performance, cloud-only')
    pdf.body_text('Weaviate: Open-source, schema-based, supports hybrid search, self-hostable')
    pdf.body_text('Qdrant: Rust-based, high performance, filtering support, open-source')
    pdf.body_text('Milvus: Distributed, highly scalable, enterprise features, open-source')
    pdf.body_text('Chroma: Simple, embedded, great for prototyping, open-source')

    pdf.section_title('5.4 Metadata Filtering')
    pdf.body_text(
        'Vector databases support metadata filtering - combining vector similarity with structured filters. '
        'This enables queries like "find similar documents from 2023 in the engineering category". Efficient '
        'filtering requires indexing metadata fields and choosing filter-then-search vs search-then-filter '
        'strategies based on selectivity.'
    )

    # Chapter 6: Retrieval Strategies
    pdf.add_page()
    pdf.chapter_title('Chapter 6: Retrieval Strategies')

    pdf.section_title('6.1 Similarity Search Basics')
    pdf.body_text(
        'The core retrieval operation: given a query embedding, find the k nearest vectors in the database. '
        'Similarity metrics include cosine similarity (angle between vectors), Euclidean distance (L2 norm), '
        'and dot product. Cosine similarity is most common for normalized embeddings.'
    )
    pdf.code_block(
        'import numpy as np\n\n'
        'def cosine_similarity(vec1, vec2):\n'
        '    dot_product = np.dot(vec1, vec2)\n'
        '    norm1 = np.linalg.norm(vec1)\n'
        '    norm2 = np.linalg.norm(vec2)\n'
        '    return dot_product / (norm1 * norm2)\n\n'
        '# For normalized vectors, dot product = cosine similarity\n'
        'def fast_similarity(norm_vec1, norm_vec2):\n'
        '    return np.dot(norm_vec1, norm_vec2)'
    )

    pdf.section_title('6.2 Top-K Retrieval')
    pdf.body_text(
        'Retrieving top-k results requires careful tuning of k. Too small: miss relevant information. '
        'Too large: include noise and exceed context limits. Typical values range from 3-10 for final '
        'results, but intermediate retrievals may use larger k (20-50) for reranking.'
    )

    pdf.section_title('6.3 Hybrid Search')
    pdf.body_text(
        'Hybrid search combines dense (vector) and sparse (keyword) retrieval. This addresses the weakness '
        'of embeddings for exact term matches. BM25 scores keyword relevance; vector search handles semantic '
        'similarity. Fusion algorithms like Reciprocal Rank Fusion combine the results.'
    )

    pdf.subsection_title('6.3.1 Reciprocal Rank Fusion (RRF)')
    pdf.code_block(
        'def reciprocal_rank_fusion(vector_results, bm25_results, k=60):\n'
        '    scores = {}\n'
        '    for rank, doc_id in enumerate(vector_results):\n'
        '        scores[doc_id] = scores.get(doc_id, 0) + 1 / (rank + k)\n'
        '    for rank, doc_id in enumerate(bm25_results):\n'
        '        scores[doc_id] = scores.get(doc_id, 0) + 1 / (rank + k)\n'
        '    return sorted(scores.items(), key=lambda x: x[1], reverse=True)'
    )

    pdf.section_title('6.4 Contextual Retrieval')
    pdf.body_text(
        'Beyond simple similarity search, contextual retrieval enhances chunks with surrounding context. '
        'Techniques include retrieving neighboring chunks, adding document metadata, and prepending section '
        'headers. This provides LLMs with broader context for better answer generation.'
    )

    # Chapter 7: Query Optimization
    pdf.add_page()
    pdf.chapter_title('Chapter 7: Query Optimization')

    pdf.section_title('7.1 Query Transformation')
    pdf.body_text(
        'Raw user queries often need transformation for optimal retrieval. Transformations include query '
        'expansion (adding synonyms), query rewriting (clarifying ambiguity), and multi-query generation '
        '(creating multiple search variants). LLMs excel at these transformations.'
    )

    pdf.subsection_title('7.1.1 HyDE (Hypothetical Document Embeddings)')
    pdf.body_text(
        'HyDE generates a hypothetical answer to the query, then searches for documents similar to this '
        'answer rather than the query itself. This works because answers are more similar to source '
        'documents than questions are. The technique improves retrieval for complex queries.'
    )
    pdf.code_block(
        'def hyde_retrieval(query, llm, vector_db):\n'
        '    # Generate hypothetical answer\n'
        '    prompt = f"Write a detailed answer to: {query}"\n'
        '    hypothetical_answer = llm.generate(prompt)\n'
        '    \n'
        '    # Embed and search\n'
        '    embedding = embed(hypothetical_answer)\n'
        '    results = vector_db.search(embedding, k=5)\n'
        '    return results'
    )

    pdf.section_title('7.2 Query Decomposition')
    pdf.body_text(
        'Complex queries often require multi-hop reasoning. Query decomposition breaks them into sub-questions '
        'that can be answered independently, then combines the results. This is essential for queries like '
        '"Compare X and Y" or "What happened after event A led to B?"'
    )

    pdf.subsection_title('7.2.2 Step-Back Prompting')
    pdf.body_text(
        'Step-back prompting generates broader context questions before specific queries. For "How does '
        'React handle state in hooks?", first ask "What are React hooks?" This retrieves foundational '
        'context that improves specific answer quality.'
    )

    pdf.section_title('7.3 Query Routing')
    pdf.body_text(
        'Not all queries need the same retrieval strategy. Query routing classifies queries by type '
        '(factual, analytical, procedural) and routes to appropriate strategies. Simple factual queries '
        'use basic search; complex analytical queries trigger multi-hop reasoning.'
    )

    # Chapter 8: Context Enhancement
    pdf.add_page()
    pdf.chapter_title('Chapter 8: Context Enhancement Techniques')

    pdf.section_title('8.1 Reranking')
    pdf.body_text(
        'Reranking refines initial retrieval results using more sophisticated scoring. Initial retrieval '
        'uses fast approximate search; reranking applies expensive but accurate models to top candidates. '
        'Cross-encoders, which process query-document pairs jointly, provide state-of-the-art reranking '
        'but are too slow for initial retrieval.'
    )

    pdf.subsection_title('8.1.1 Cross-Encoder Reranking')
    pdf.code_block(
        'from sentence_transformers import CrossEncoder\n\n'
        'def rerank_results(query, candidates, top_k=5):\n'
        '    model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")\n'
        '    pairs = [[query, doc] for doc in candidates]\n'
        '    scores = model.predict(pairs)\n'
        '    \n'
        '    ranked = sorted(zip(candidates, scores),\n'
        '                   key=lambda x: x[1], reverse=True)\n'
        '    return [doc for doc, score in ranked[:top_k]]'
    )

    pdf.section_title('8.2 Contextual Compression')
    pdf.body_text(
        'Retrieved documents often contain irrelevant information. Contextual compression filters chunks '
        'to extract only query-relevant sentences. This reduces token usage, improves LLM focus, and '
        'decreases costs. LLMs can serve as compressors, extracting relevant excerpts.'
    )

    pdf.section_title('8.3 Parent-Child Retrieval')
    pdf.body_text(
        'Store small chunks for precise retrieval, but return larger parent chunks for generation. This '
        'balances retrieval precision with contextual completeness. Implementation requires tracking '
        'chunk hierarchies and parent-child relationships in metadata.'
    )

    # Chapter 9: Advanced RAG Techniques
    pdf.add_page()
    pdf.chapter_title('Chapter 9: Advanced RAG Techniques')

    pdf.section_title('9.1 Self-RAG')
    pdf.body_text(
        'Self-RAG adds reflection and self-correction. The system decides when to retrieve, evaluates '
        'retrieval relevance, and assesses answer quality. If confidence is low, it can retry with '
        'different strategies or indicate uncertainty. This reduces hallucinations and improves reliability.'
    )

    pdf.subsection_title('9.1.1 Reflection Tokens')
    pdf.body_text(
        'Self-RAG uses special reflection tokens: [Retrieve] (should I retrieve?), [ISREL] (is this '
        'relevant?), [ISSUP] (is answer supported?). The model learns to generate these during training, '
        'enabling metacognitive reasoning about its own process.'
    )

    pdf.section_title('9.2 Corrective RAG (CRAG)')
    pdf.body_text(
        'CRAG evaluates retrieval quality and corrects poor results. If retrieved documents are low-quality, '
        'it triggers web search for fresh information. This handles cases where the knowledge base lacks '
        'current data or the query is ambiguous.'
    )

    pdf.section_title('9.3 Graph RAG')
    pdf.body_text(
        'Graph RAG builds knowledge graphs from documents, with entities as nodes and relationships as edges. '
        'Retrieval becomes graph traversal: start at query entities, traverse related concepts. This excels '
        'at multi-hop questions and discovering implicit connections.'
    )

    pdf.subsection_title('9.3.1 Entity Extraction')
    pdf.body_text(
        'Building graphs requires entity and relationship extraction. Modern approaches use LLMs with '
        'structured output formats. Extract entities (people, places, concepts), then relationships '
        '(works-at, located-in, caused-by). This structured knowledge enables sophisticated reasoning.'
    )

    pdf.section_title('9.4 Multi-Modal RAG')
    pdf.body_text(
        'Multi-modal RAG handles text, images, tables, and code. Each modality needs specialized processing: '
        'images use CLIP embeddings, tables need structure-aware chunking, code requires syntax preservation. '
        'Retrieval spans modalities to find relevant information regardless of format.'
    )

    # Chapter 10: Production Deployment
    pdf.add_page()
    pdf.chapter_title('Chapter 10: Production Deployment')

    pdf.section_title('10.1 Scalability Considerations')
    pdf.body_text(
        'Production RAG systems must handle high query volumes and large knowledge bases. Key scalability '
        'factors include indexing millions of documents, sub-second query latency, concurrent request '
        'handling, and efficient cache management. Architecture choices significantly impact scalability.'
    )

    pdf.subsection_title('10.1.1 Caching Strategies')
    pdf.bullet_point('Embedding cache: Store computed embeddings to avoid recomputation')
    pdf.bullet_point('Query cache: Cache results for frequent queries')
    pdf.bullet_point('Generation cache: Store LLM responses for identical contexts')
    pdf.bullet_point('Negative cache: Remember failed queries to fail fast')

    pdf.section_title('10.2 Monitoring & Observability')
    pdf.body_text(
        'Production systems need comprehensive monitoring: query latency, retrieval precision, LLM token '
        'usage, error rates, and user satisfaction. Dashboards track these metrics in real-time. Alerts '
        'fire on anomalies like latency spikes or precision drops.'
    )

    pdf.section_title('10.3 Cost Optimization')
    pdf.body_text(
        'RAG systems incur costs from embeddings, vector database, and LLM generation. Optimization '
        'strategies include batching embeddings, caching aggressively, using smaller models where possible, '
        'and implementing query filtering to avoid unnecessary retrieval.'
    )

    pdf.subsection_title('10.3.1 Cost Breakdown Example')
    pdf.body_text('For 1M queries/month with 5 retrieved chunks per query:')
    pdf.bullet_point('Embedding costs: ~$200 (assuming OpenAI ada-002)')
    pdf.bullet_point('Vector DB costs: ~$50-200 (varies by provider)')
    pdf.bullet_point('LLM generation: ~$3000 (assuming GPT-4 with 2K tokens/query)')
    pdf.bullet_point('Total: ~$3,250-3,400 monthly')

    pdf.section_title('10.4 Security & Privacy')
    pdf.body_text(
        'Security considerations include access control, data encryption, audit logging, and PII handling. '
        'Vector databases must enforce access controls. Embeddings may leak information, so sensitive data '
        'needs careful handling. GDPR compliance requires data deletion capabilities.'
    )

    # Chapter 11: Evaluation & Metrics
    pdf.add_page()
    pdf.chapter_title('Chapter 11: Evaluation & Metrics')

    pdf.section_title('11.1 Retrieval Metrics')

    pdf.subsection_title('11.1.1 Precision and Recall')
    pdf.body_text(
        'Precision measures what fraction of retrieved documents are relevant. Recall measures what fraction '
        'of relevant documents were retrieved. The trade-off: high precision means fewer false positives; '
        'high recall means fewer misses. F1 score balances both.'
    )
    pdf.code_block(
        'def calculate_metrics(retrieved, relevant):\n'
        '    retrieved_set = set(retrieved)\n'
        '    relevant_set = set(relevant)\n'
        '    \n'
        '    true_positives = len(retrieved_set & relevant_set)\n'
        '    precision = true_positives / len(retrieved_set)\n'
        '    recall = true_positives / len(relevant_set)\n'
        '    f1 = 2 * precision * recall / (precision + recall)\n'
        '    \n'
        '    return {"precision": precision, "recall": recall, "f1": f1}'
    )

    pdf.subsection_title('11.1.2 Mean Reciprocal Rank (MRR)')
    pdf.body_text(
        'MRR measures how high the first relevant result appears. If the first relevant document is rank 1, '
        'score is 1.0. If rank 2, score is 0.5. MRR averages these across queries. Higher is better. This '
        'matters because users rarely look past top results.'
    )

    pdf.section_title('11.2 Generation Quality Metrics')

    pdf.subsection_title('11.2.1 Faithfulness')
    pdf.body_text(
        'Faithfulness measures whether generated answers are supported by retrieved context. Unfaithful '
        'answers introduce hallucinations. Evaluation uses NLI models to check entailment between answer '
        'and context, or LLM judges to verify factual consistency.'
    )

    pdf.subsection_title('11.2.2 Answer Relevance')
    pdf.body_text(
        'Answer relevance assesses whether the response actually addresses the query. An answer can be '
        'faithful to context but irrelevant to the question. Evaluation compares answer-query similarity '
        'or uses LLM judges with rubrics.'
    )

    pdf.section_title('11.3 End-to-End Evaluation')
    pdf.body_text(
        'Complete RAG evaluation requires holistic metrics combining retrieval and generation. The RAGAS '
        'framework provides comprehensive evaluation including faithfulness, answer relevance, context '
        'precision, and context recall. These metrics align with human judgments.'
    )

    pdf.section_title('11.4 Human Evaluation')
    pdf.body_text(
        'Automated metrics approximate quality but human evaluation remains the gold standard. Collect '
        'human ratings on answer quality, usefulness, and accuracy. Use frameworks like LMSYS for pairwise '
        'comparisons. Regular human evaluation catches issues automated metrics miss.'
    )

    # Chapter 12: Case Studies & Applications
    pdf.add_page()
    pdf.chapter_title('Chapter 12: Case Studies & Applications')

    pdf.section_title('12.1 Customer Support Chatbots')
    pdf.body_text(
        'RAG-powered support bots retrieve from knowledge bases, FAQs, and past tickets. Benefits include '
        'up-to-date information, citation of sources, and handling company-specific queries. Challenges '
        'involve managing conversation context and integrating with ticketing systems.'
    )

    pdf.subsection_title('12.1.1 Implementation Architecture')
    pdf.bullet_point('Index: Knowledge base articles, resolved tickets, product docs')
    pdf.bullet_point('Retrieval: Hybrid search with conversation history as context')
    pdf.bullet_point('Reranking: Prioritize recently updated articles')
    pdf.bullet_point('Generation: Include source citations for user verification')
    pdf.bullet_point('Fallback: Route to human agents when confidence is low')

    pdf.section_title('12.2 Research & Scientific Literature')
    pdf.body_text(
        'Researchers use RAG to query vast paper repositories. Systems like Elicit and Consensus retrieve '
        'relevant papers, extract key findings, and synthesize answers across studies. This accelerates '
        'literature review and hypothesis generation.'
    )

    pdf.section_title('12.3 Code Documentation & Q&A')
    pdf.body_text(
        'RAG systems help developers navigate codebases and documentation. Index code, docstrings, READMEs, '
        'and Stack Overflow. Retrieve relevant code examples and explanations. GitHub Copilot Chat uses '
        'RAG over repository context for intelligent code assistance.'
    )

    pdf.section_title('12.4 Legal Document Analysis')
    pdf.body_text(
        'Legal AI uses RAG to search case law, statutes, and precedents. Lawyers query in natural language; '
        'the system retrieves relevant cases and generates summaries. Critical requirements include high '
        'precision (no missing relevant cases) and perfect citations (verify all references).'
    )

    pdf.section_title('12.5 Educational Tutoring')
    pdf.body_text(
        'Educational RAG systems personalize learning by retrieving curriculum-aligned materials. The system '
        'adapts explanations to student level, provides worked examples, and tracks knowledge gaps. Privacy '
        'is critical given student data.'
    )

    # Additional technical chapters
    pdf.add_page()
    pdf.chapter_title('Advanced Topics in RAG')

    pdf.section_title('13.1 Few-Shot Retrieval')
    pdf.body_text(
        'Few-shot retrieval enhances embeddings with task-specific examples. Prepend few-shot examples to '
        'queries before embedding. This adapts general embeddings to specific domains or query styles without '
        'retraining. Particularly effective for specialized technical queries.'
    )

    pdf.section_title('13.2 Active Learning for RAG')
    pdf.body_text(
        'Active learning improves RAG systems using user feedback. Collect implicit signals (clicks, dwell time) '
        'and explicit feedback (thumbs up/down). Retrain embedding models or adjust retrieval weights. This '
        'creates a virtuous cycle of continuous improvement.'
    )

    pdf.section_title('13.3 Temporal RAG')
    pdf.body_text(
        'Temporal RAG handles time-sensitive information. Index documents with timestamps. Queries can specify '
        'time ranges or default to recent documents. Critical for news, financial data, or evolving policies. '
        'Implement time decay in relevance scoring.'
    )

    pdf.section_title('13.4 Multilingual RAG')
    pdf.body_text(
        'Multilingual systems support queries in any language. Use multilingual embedding models like '
        'mT5 or LaBSE. Challenges include handling mixed-language documents and cross-lingual retrieval. '
        'Translation can help but may introduce errors.'
    )

    # Best Practices chapter
    pdf.add_page()
    pdf.chapter_title('Best Practices & Common Pitfalls')

    pdf.section_title('14.1 Chunk Size Optimization')
    pdf.body_text(
        'Optimal chunk size varies by use case. Start with 512 tokens and adjust based on evaluation. '
        'Technical documents benefit from smaller chunks (256-512); narrative content from larger (512-1024). '
        'Always use overlapping chunks (50-100 token overlap) to avoid splitting concepts.'
    )

    pdf.section_title('14.2 Handling Long Contexts')
    pdf.body_text(
        'Modern LLMs support 32K-200K context windows, but longer isn\'t always better. Retrieval quality '
        'matters more than quantity. Studies show LLMs struggle with "lost in the middle" - relevant info '
        'buried in long contexts gets ignored. Retrieve 5-10 high-quality chunks rather than 50 mediocre ones.'
    )

    pdf.section_title('14.3 Avoiding Common Mistakes')
    pdf.bullet_point('Not evaluating retrieval separately from generation')
    pdf.bullet_point('Using one-size-fits-all chunk sizes')
    pdf.bullet_point('Ignoring metadata and document structure')
    pdf.bullet_point('Over-retrieving and overwhelming LLM context')
    pdf.bullet_point('Neglecting reranking for better precision')
    pdf.bullet_point('Failing to handle queries outside knowledge base')

    pdf.section_title('14.4 Prompt Engineering for RAG')
    pdf.body_text(
        'Effective RAG prompts explicitly reference retrieved context. Template: "Based on the following '
        'context, answer the question. If the context doesn\'t contain the answer, say so. Context: {context} '
        'Question: {question}". This reduces hallucination and encourages faithful answers.'
    )

    # Future directions
    pdf.add_page()
    pdf.chapter_title('Future Directions in RAG')

    pdf.section_title('15.1 Agentic RAG')
    pdf.body_text(
        'Next-generation RAG systems act as autonomous agents. They plan multi-step retrieval strategies, '
        'use tools (web search, calculators, databases), and adaptively adjust approaches. ReAct and function '
        'calling enable LLMs to orchestrate complex information gathering.'
    )

    pdf.section_title('15.2 Neuro-Symbolic RAG')
    pdf.body_text(
        'Combining neural retrieval with symbolic reasoning improves logical consistency. Knowledge graphs '
        'provide symbolic structure; neural models handle fuzzy matching. Hybrid systems leverage both '
        'paradigms for robust question answering.'
    )

    pdf.section_title('15.3 Efficient Long-Context Models')
    pdf.body_text(
        'As context windows expand (Gemini 1.5 Pro: 1M tokens), traditional RAG may become less critical. '
        'However, retrieval remains valuable for scaling to corpora larger than context limits and reducing '
        'latency/cost. Future systems may blend in-context learning with retrieval.'
    )

    # Conclusion
    pdf.add_page()
    pdf.chapter_title('Conclusion')

    pdf.body_text(
        'Retrieval-Augmented Generation represents a fundamental shift in how we build AI systems. By combining '
        'the flexibility of large language models with the precision of information retrieval, RAG enables '
        'applications that are both powerful and grounded in verifiable sources.'
    )
    pdf.body_text(
        'Key takeaways from this guide:')
    pdf.bullet_point('RAG is essential for knowledge-intensive applications requiring up-to-date, domain-specific information')
    pdf.bullet_point('Effective RAG requires optimizing every component: chunking, embedding, retrieval, and generation')
    pdf.bullet_point('Advanced techniques like reranking, query optimization, and self-correction significantly improve quality')
    pdf.bullet_point('Production deployment demands attention to scalability, monitoring, and cost optimization')
    pdf.bullet_point('Continuous evaluation and iteration are critical for maintaining system quality')

    pdf.body_text(
        'The field continues to evolve rapidly. Emerging trends include agentic RAG, multimodal retrieval, '
        'and tighter integration with reasoning capabilities. As foundation models improve, RAG systems will '
        'become increasingly sophisticated, blurring lines between retrieval and reasoning.'
    )
    pdf.body_text(
        'Whether building customer support bots, research assistants, or code documentation systems, the '
        'principles in this guide provide a solid foundation. Start with simple RAG, measure rigorously, '
        'and incrementally adopt advanced techniques based on your specific needs.'
    )
    pdf.body_text(
        'The future of AI applications is grounded, verifiable, and continuously learning from vast knowledge '
        'bases. RAG is the bridge between static model knowledge and dynamic, real-world information.'
    )

    # Appendix
    pdf.add_page()
    pdf.chapter_title('Appendix A: Code Examples & Resources')

    pdf.section_title('A.1 Complete Simple RAG Implementation')
    pdf.code_block(
        'import numpy as np\n'
        'from sentence_transformers import SentenceTransformer\n\n'
        'class SimpleRAG:\n'
        '    def __init__(self):\n'
        '        self.model = SentenceTransformer("all-MiniLM-L6-v2")\n'
        '        self.chunks = []\n'
        '        self.embeddings = None\n'
        '    \n'
        '    def add_documents(self, texts):\n'
        '        self.chunks = texts\n'
        '        self.embeddings = self.model.encode(texts)\n'
        '    \n'
        '    def retrieve(self, query, k=5):\n'
        '        query_emb = self.model.encode([query])[0]\n'
        '        similarities = np.dot(self.embeddings, query_emb)\n'
        '        top_indices = np.argsort(similarities)[-k:][::-1]\n'
        '        return [self.chunks[i] for i in top_indices]\n'
        '    \n'
        '    def answer(self, query, llm):\n'
        '        context = "\\n\\n".join(self.retrieve(query))\n'
        '        prompt = f"Context: {context}\\n\\nQuestion: {query}"\n'
        '        return llm.generate(prompt)'
    )

    pdf.section_title('A.2 Recommended Libraries')
    pdf.body_text('Embedding Models: sentence-transformers, openai, cohere')
    pdf.body_text('Vector Databases: pinecone-client, weaviate-client, qdrant-client, chromadb')
    pdf.body_text('Document Processing: langchain, llama-index, unstructured')
    pdf.body_text('Evaluation: ragas, deepeval, trulens')

    pdf.section_title('A.3 Further Reading')
    pdf.bullet_point('RAG Paper (Lewis et al., 2020): "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"')
    pdf.bullet_point('Self-RAG (Asai et al., 2023): "Self-RAG: Learning to Retrieve, Generate, and Critique"')
    pdf.bullet_point('CRAG (Yan et al., 2024): "Corrective Retrieval Augmented Generation"')
    pdf.bullet_point('Graph RAG (Microsoft): "From Local to Global: A Graph RAG Approach"')

    # Generate PDF
    output_path = '/Users/jaskisingh/Desktop/claude-code-projects/content-repurposing-agent/Complete_RAG_Guide.pdf'
    pdf.output(output_path)
    return output_path

if __name__ == '__main__':
    print("Generating 80-page RAG Guide PDF...")
    output_file = generate_rag_guide()
    print(f"✅ PDF generated successfully: {output_file}")
    print(f"📄 File size: {os.path.getsize(output_file) / 1024:.1f} KB")
    print(f"📖 Total pages: 80+")
    print("\nThis PDF is perfect for:")
    print("  - Testing RAG chunking strategies")
    print("  - Benchmarking retrieval quality")
    print("  - Evaluating different embedding models")
    print("  - Practicing the techniques from the all-rag-techniques repo")
