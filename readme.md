## Architecture

```mermaid
flowchart TB
    subgraph ING["01 · KNOWLEDGE INGESTION"]
        A([PDF Upload]) --> B["PyMuPDF · Text Extraction"]
        B --> C["Markdown Header Splitting"]
        C --> D["Recursive Chunking"]
        D --> E["LLM Metadata Extraction"]
        E --> F["Gemini Embeddings"]
        F --> G[("Neon PostgreSQL · pgvector")]
    end

    subgraph RET["02 · HYBRID RETRIEVAL & GENERATION"]
        H([User Query]) --> I["Parallel Retrieval"]
        I --> J["Vector Similarity Search"]
        I --> K["BM25 Keyword Search"]
        G -.-> J
        G -.-> K
        J --> L["Fusion · Deduplication"]
        K --> L
        L --> M["Reranking · Top-K Filtering"]
        M --> N["LLM · Context + Prompt"]
        N --> O([Grounded Response])
    end

    classDef input fill:#172554,stroke:#60A5FA,color:#fff
    classDef process fill:#1E293B,stroke:#64748B,color:#F8FAFC
    classDef storage fill:#064E3B,stroke:#34D399,color:#fff
    classDef output fill:#312E81,stroke:#A78BFA,color:#fff

    class A,H input
    class B,C,D,E,F,I,J,K,L,M,N process
    class G storage
    class O output

    style ING fill:#0F172A,stroke:#475569,color:#E2E8F0
    style RET fill:#0F172A,stroke:#475569,color:#E2E8F0
```
