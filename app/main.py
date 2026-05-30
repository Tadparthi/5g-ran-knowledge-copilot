from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI, HTTPException

from app.rag_service import RAGService
from app.schemas import AskRequest, AskResponse, HealthResponse, SourcesResponse


ROOT_DIR = Path(__file__).resolve().parents[1]
SERVICE_NAME = "5g-ran-knowledge-copilot-api"
VERSION = "0.6.0"

app = FastAPI(
    title="5G RAN Knowledge Copilot API",
    description=(
        "A RAG-powered telecom engineering assistant with source-grounded "
        "answers, citations, missing KPI suggestions, and guardrails."
    ),
    version=VERSION,
)

rag_service = RAGService(ROOT_DIR)


@app.get("/", response_model=HealthResponse)
def root() -> HealthResponse:
    return health()


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service=SERVICE_NAME,
        version=VERSION,
        retrieval_backends=["local", "chroma_optional"],
    )


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    try:
        response = rag_service.ask(
            question=request.question,
            top_k=request.top_k,
            backend=request.backend,
        )
        return AskResponse(**response)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/sources", response_model=SourcesResponse)
def sources() -> SourcesResponse:
    try:
        source_rows = rag_service.list_sources()
        return SourcesResponse(count=len(source_rows), sources=source_rows)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
