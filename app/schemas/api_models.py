from __future__ import annotations

from typing import Any, Literal
from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, description="Telecom/RAN question to answer.")
    top_k: int = Field(6, ge=1, le=20, description="Number of chunks to retrieve.")
    backend: Literal["local", "chroma"] = Field(
        "local",
        description="Retrieval backend. Local works without optional dependencies.",
    )


class CitationModel(BaseModel):
    citation_id: str
    source_file: str
    source_path: str
    heading: str
    source_type: str
    score: float


class RetrievedContextModel(BaseModel):
    chunk_id: str
    score: float
    source_file: str | None = None
    source_path: str | None = None
    source_type: str | None = None
    domain: str | None = None
    scenario: str | None = None
    issue_type: str | None = None
    heading: str | None = None
    text: str


class AskResponse(BaseModel):
    question: str
    answer: str
    likely_issue: str
    confidence: str
    citations: list[CitationModel]
    missing_kpis: list[str]
    retrieved_context: list[RetrievedContextModel]


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    retrieval_backends: list[str]


class SourceSummary(BaseModel):
    source_file: str
    source_path: str
    source_type: str
    title: str | None = None
    domain: str | None = None
    scenario: str | None = None
    issue_type: str | None = None


class SourcesResponse(BaseModel):
    count: int
    sources: list[SourceSummary]
