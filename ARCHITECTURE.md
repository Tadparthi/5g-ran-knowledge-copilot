# Architecture

```text
User Question
  → FastAPI / Streamlit
  → RAG Service
  → Retriever
  → Knowledge Base Chunks
  → Grounded Answer Generator
  → Citations + Missing KPIs + Guardrails
  → User Response
```

## Components

- `document_loader.py`: reads Markdown and extracts YAML-style metadata.
- `chunker.py`: splits documents by headings and preserves source metadata.
- `local_vector_index.py`: builds a no-API local retrieval index.
- `chroma_index.py`: optional ChromaDB retrieval path.
- `rag_answer.py`: creates grounded responses with citations and missing KPIs.
- `rag_service.py`: service layer used by CLI, API, and dashboard.
- `main.py`: FastAPI backend.
- `streamlit_app.py`: dashboard.
- `rag_eval.py`: evaluation suite.
