# 5G RAN Knowledge Copilot

A production-style Retrieval-Augmented Generation project for telecom engineering Q&A.

## Portfolio Summary

5G RAN Knowledge Copilot is a RAG-powered telecom engineering assistant built around a curated knowledge base of 5G NR KPI definitions, troubleshooting playbooks, O-RAN policy guardrails, and synthetic RCA cases.

The system supports Markdown knowledge-base ingestion, metadata extraction, heading-based chunking, local vector retrieval, optional ChromaDB retrieval, grounded answer generation, source citations, missing KPI recommendations, O-RAN/RAN guardrail warnings, RAG evaluation, FastAPI, Streamlit, and Docker.

## Architecture

```text
Curated Knowledge Base
        ↓
Markdown Loader + Metadata Parser
        ↓
Heading-Based Chunker
        ↓
Vector Index
        ↓
Retriever
        ↓
Grounded Answer Generator
        ↓
Citations + Missing KPIs + Guardrails
        ↓
FastAPI / Streamlit Dashboard
        ↓
RAG Evaluation Suite
```

## Quick Start

```bash
pip install -r requirements.txt
python scripts/validate_kb.py
python scripts/inspect_chunks.py
python scripts/build_local_index.py
python scripts/ask_local_rag.py "Why is PUCCH utilization high during busy hour?"
```

Run API:

```bash
python scripts/run_api.py
```

Open:

```text
http://127.0.0.1:8000/docs
```

Run dashboard:

```bash
python scripts/run_dashboard.py
```

Open:

```text
http://localhost:8501
```

Run evals:

```bash
python scripts/run_rag_evals.py
```

## Docker

```bash
docker compose up --build
```

Open:

```text
API:       http://localhost:8000/docs
Dashboard: http://localhost:8501
```

Stop:

```bash
docker compose down
```

## API Endpoints

```text
GET  /health
GET  /sources
POST /ask
```

## Portfolio Positioning

> A 5G RAN Knowledge Copilot using Retrieval-Augmented Generation over a curated telecom engineering playbook, enabling source-grounded RCA support for capacity, RF quality, mobility, RACH/accessibility, PUCCH, and O-RAN policy guardrails.

## Current Limitations

- Default retrieval uses a deterministic local hashed vector index for no-API local testing.
- ChromaDB is optional.
- LLM answer generation is not enabled by default.
- Knowledge base is curated/synthetic and does not include proprietary vendor manuals.
- Evals provide directional quality measurement, not production-grade human evaluation.
