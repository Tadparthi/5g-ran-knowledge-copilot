from __future__ import annotations

from pathlib import Path
from typing import Any
import json

from app.retrieval.local_vector_index import hashed_embedding, build_vector_text


def _clean_chroma_metadata(metadata: dict[str, Any]) -> dict[str, Any]:
    """
    Chroma metadata values must be simple scalar values.

    Lists are converted to comma-separated strings.
    Complex values are converted to strings.
    """
    clean_metadata: dict[str, Any] = {}

    for key, value in metadata.items():
        if isinstance(value, (str, int, float, bool)) or value is None:
            clean_metadata[key] = value
        elif isinstance(value, list):
            clean_metadata[key] = ", ".join(str(v) for v in value)
        else:
            clean_metadata[key] = str(value)

    return clean_metadata


def build_chroma_index(
    chunks_jsonl: Path,
    persist_dir: Path,
    collection_name: str = "telecom_rag_kb",
    dimensions: int = 384,
):
    """
    Build a ChromaDB index from chunks_preview.jsonl.

    Requires:
        pip install chromadb

    Important:
    This version passes embeddings directly to Chroma instead of registering
    a custom embedding function. That avoids compatibility errors like:
        AttributeError: 'LocalHashEmbeddingFunction' object has no attribute 'name'
    """
    try:
        import chromadb
    except ImportError as exc:
        raise ImportError(
            "ChromaDB is not installed. Run: pip install chromadb"
        ) from exc

    persist_dir.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(path=str(persist_dir))

    # Delete/recreate for clean local builds.
    try:
        client.delete_collection(collection_name)
    except Exception:
        pass

    collection = client.get_or_create_collection(
        name=collection_name,
        metadata={"description": "5G RAN Knowledge Copilot KB"},
    )

    ids: list[str] = []
    documents: list[str] = []
    embeddings: list[list[float]] = []
    metadatas: list[dict[str, Any]] = []

    with chunks_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue

            row = json.loads(line)
            metadata = row.get("metadata", {})
            vector_text = build_vector_text(row["text"], metadata)

            ids.append(row["chunk_id"])
            documents.append(vector_text)
            embeddings.append(hashed_embedding(vector_text, dimensions=dimensions))
            metadatas.append(_clean_chroma_metadata(metadata))

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    return {
        "collection_name": collection_name,
        "count": collection.count(),
        "persist_dir": str(persist_dir),
        "dimensions": dimensions,
    }


def query_chroma(
    persist_dir: Path,
    query: str,
    collection_name: str = "telecom_rag_kb",
    top_k: int = 5,
    dimensions: int = 384,
):
    """
    Query the Chroma index.

    This version sends query_embeddings directly instead of relying on
    Chroma to call a custom embedding function.
    """
    try:
        import chromadb
    except ImportError as exc:
        raise ImportError(
            "ChromaDB is not installed. Run: pip install chromadb"
        ) from exc

    client = chromadb.PersistentClient(path=str(persist_dir))
    collection = client.get_collection(name=collection_name)

    query_embedding = hashed_embedding(query, dimensions=dimensions)

    return collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )
