# Architecture Decision Records (ADRs)

An ADR is a short note explaining **one important decision**: what we chose, why, and what we gave up. Future you (and teammates, and AI assistants) will thank you.

## When to write one
- Choosing or changing a library, database, model, or hosting
- Changing a rule in `AGENTS.md`
- Anything you'd be annoyed to rediscover in 3 months

## How
1. Copy [template.md](template.md) to `ADR-00NN-short-title.md`
2. Fill it in (keep it to one page)
3. Status: Proposed -> Accepted
4. Never edit an accepted ADR's decision. Write a new ADR that **supersedes** it and update the old one's status.

## Index
| # | Title | Status |
|---|---|---|
| [0001](ADR-0001-use-rag-instead-of-fine-tuning.md) | Use RAG instead of fine-tuning | Accepted |
| [0002](ADR-0002-use-langchain.md) | Use LangChain as the framework | Accepted |
| [0003](ADR-0003-local-embeddings.md) | Use local HuggingFace embeddings | Accepted |
| [0004](ADR-0004-gemini-free-tier-llm.md) | Use Gemini API free tier as the LLM | Accepted |
| [0005](ADR-0005-chroma-vector-db.md) | Use Chroma as the vector database | Accepted |
| [0006](ADR-0006-chunking-strategy.md) | Chunk size 1000 / overlap 150 | Accepted |
| [0007](ADR-0007-streamlit-ui.md) | Use Streamlit for the UI | Accepted |
| [0008](ADR-0008-citations-from-metadata.md) | Build citations from metadata | Accepted |
| [0009](ADR-0009-optional-fastapi-layer.md) | Add an optional FastAPI layer | Proposed |
