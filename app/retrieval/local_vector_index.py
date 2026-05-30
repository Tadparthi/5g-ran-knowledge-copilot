from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import hashlib
import json
import math
import re


TOKEN_RE = re.compile(r"[a-zA-Z0-9_+\-/]{2,}")

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "when", "then",
    "than", "should", "would", "could", "about", "between", "during", "where",
    "what", "which", "while", "also", "have", "has", "had", "are", "was", "were",
    "been", "being", "not", "but", "can", "may", "will", "shall", "its", "it",
    "use", "used", "using", "issue", "cell", "network", "guide", "case",
}


@dataclass
class SearchResult:
    chunk_id: str
    score: float
    text: str
    metadata: dict[str, Any]


def tokenize(text: str) -> list[str]:
    """Tokenize text for a lightweight local retrieval baseline."""
    tokens = [m.group(0).lower() for m in TOKEN_RE.finditer(text)]
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


def stable_hash(value: str) -> int:
    return int(hashlib.sha1(value.encode("utf-8")).hexdigest(), 16)


def hashed_embedding(text: str, dimensions: int = 384) -> list[float]:
    """
    Create a deterministic local embedding-like vector using feature hashing.

    This is not a substitute for OpenAI or sentence-transformer embeddings,
    but it is useful for immediate local testing without API keys.
    """
    vec = [0.0] * dimensions
    tokens = tokenize(text)

    for token in tokens:
        idx = stable_hash(token) % dimensions
        sign = 1.0 if stable_hash("sign:" + token) % 2 == 0 else -1.0
        vec[idx] += sign

    norm = math.sqrt(sum(v * v for v in vec))
    if norm == 0:
        return vec

    return [v / norm for v in vec]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    return sum(x * y for x, y in zip(a, b))


def build_local_index(chunks_jsonl: Path, index_path: Path, dimensions: int = 384) -> dict[str, Any]:
    """
    Build a small local vector index from chunks_preview.jsonl.

    Input row format:
    {
      "chunk_id": "...",
      "text": "...",
      "metadata": {...}
    }
    """
    rows = []
    with chunks_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                vector_text = build_vector_text(row["text"], row.get("metadata", {}))
                row["embedding"] = hashed_embedding(vector_text, dimensions=dimensions)
                rows.append(row)

    index = {
        "index_type": "local_hashed_vector_index",
        "version": "0.1.0",
        "dimensions": dimensions,
        "chunk_count": len(rows),
        "rows": rows,
    }

    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    return index


def build_vector_text(text: str, metadata: dict[str, Any]) -> str:
    """
    Combine metadata and chunk text so search can match domain/scenario terms
    even when the section text is short.
    """
    fields = [
        metadata.get("title", ""),
        metadata.get("domain", ""),
        metadata.get("technology", ""),
        metadata.get("scenario", ""),
        metadata.get("issue_type", ""),
        metadata.get("heading", ""),
        metadata.get("source_type", ""),
        " ".join(metadata.get("primary_kpis", []) if isinstance(metadata.get("primary_kpis"), list) else []),
        text,
    ]
    return "\n".join(str(x) for x in fields if x)


def load_local_index(index_path: Path) -> dict[str, Any]:
    return json.loads(index_path.read_text(encoding="utf-8"))


def search_local_index(
    query: str,
    index: dict[str, Any],
    top_k: int = 5,
    source_type: str | None = None,
    domain: str | None = None,
    issue_type: str | None = None,
) -> list[SearchResult]:
    """Search the local index with optional metadata filters."""
    dimensions = int(index.get("dimensions", 384))
    query_vec = hashed_embedding(query, dimensions=dimensions)

    results: list[SearchResult] = []

    for row in index.get("rows", []):
        metadata = row.get("metadata", {})

        if source_type and metadata.get("source_type") != source_type:
            continue
        if domain and metadata.get("domain") != domain:
            continue
        if issue_type and metadata.get("issue_type") != issue_type:
            continue

        score = cosine_similarity(query_vec, row.get("embedding", []))
        results.append(
            SearchResult(
                chunk_id=row["chunk_id"],
                score=score,
                text=row["text"],
                metadata=metadata,
            )
        )

    results.sort(key=lambda r: r.score, reverse=True)
    return results[:top_k]


def format_result(result: SearchResult, max_chars: int = 360) -> str:
    text = " ".join(result.text.split())
    if len(text) > max_chars:
        text = text[:max_chars].rstrip() + "..."

    source = result.metadata.get("source_path") or result.metadata.get("source_file", "unknown")
    heading = result.metadata.get("heading", "")
    source_type = result.metadata.get("source_type", "")
    domain = result.metadata.get("domain", "")

    return (
        f"score={result.score:.4f} | source={source} | type={source_type} | domain={domain}\n"
        f"heading={heading}\n"
        f"{text}"
    )
