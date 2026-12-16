## Architecture

```mermaid
flowchart TD
    %% Ingestion Pipeline
    subgraph Ingestion ["1. Document Ingestion Pipeline"]
        A[User Uploads PDF] --> B[Text Extraction<br/>PyMuPDF / pymupdf4llm]
        B --> C[Markdown Header Chunking<br/>MarkdownHeaderTextSplitter]
        C --> D[Recursive Text Chunking<br/>RecursiveCharacterTextSplitter]
        D --> E[Metadata Extraction]
        E --> F[Generate Embeddings]
        F --> G[(Neon PostgreSQL<br/>pgvector Store)]
    end

    %% Retrieval & Generation Pipeline
    subgraph Retrieval ["2. Hybrid Retrieval & Generation"]
        H[User Query] --> I[Vector Similarity Search]
        H --> J[BM25 Keyword Search]
        G -.-> I
        G -.-> J
        I --> K[Combine & Deduplicate Chunks]
        J --> K
        K --> L[Reranker Model<br/>Score & Filter Top-K]
        L --> M[LLM Context + Prompt]
        M --> N[Final Grounded Answer]
    end
```
