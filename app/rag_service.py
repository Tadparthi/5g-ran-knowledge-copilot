from __future__ import annotations

from pathlib import Path
from typing import Any
import subprocess
import sys

from app.generation import generate_grounded_answer
from app.ingestion import load_markdown_documents
from app.retrieval import load_local_index, search_local_index
from app.retrieval.local_vector_index import SearchResult


class RAGService:
    """
    Service wrapper around retrieval + answer generation.

    Default backend is the local index because it works without API keys
    and without optional dependencies.
    """

    def __init__(self, root_dir: Path):
        self.root_dir = root_dir
        self.kb_dir = root_dir / "knowledge_base"
        self.artifacts_dir = root_dir / "artifacts"
        self.local_index_path = self.artifacts_dir / "local_vector_index.json"
        self.chroma_dir = root_dir / "vector_store" / "chroma"
        self._local_index: dict[str, Any] | None = None

    def ensure_local_index(self) -> None:
        if self.local_index_path.exists():
            return

        result = subprocess.run(
            [sys.executable, str(self.root_dir / "scripts" / "build_local_index.py")],
            cwd=str(self.root_dir),
        )
        if result.returncode != 0:
            raise RuntimeError("Failed to build local vector index.")

    def get_local_index(self) -> dict[str, Any]:
        self.ensure_local_index()
        if self._local_index is None:
            self._local_index = load_local_index(self.local_index_path)
        return self._local_index

    def ask_local(self, question: str, top_k: int = 6) -> dict[str, Any]:
        index = self.get_local_index()
        results = search_local_index(question, index, top_k=top_k)
        answer = generate_grounded_answer(question, results)
        return answer.to_dict()

    def ask_chroma(self, question: str, top_k: int = 6) -> dict[str, Any]:
        try:
            from app.retrieval.chroma_index import query_chroma
        except ImportError as exc:
            raise RuntimeError("Chroma backend is unavailable. Install chromadb first.") from exc

        if not self.chroma_dir.exists():
            result = subprocess.run(
                [sys.executable, str(self.root_dir / "scripts" / "build_chroma_index.py")],
                cwd=str(self.root_dir),
            )
            if result.returncode != 0:
                raise RuntimeError("Failed to build Chroma index.")

        response = query_chroma(self.chroma_dir, question, top_k=top_k)
        results = self._chroma_response_to_search_results(response)
        answer = generate_grounded_answer(question, results)
        return answer.to_dict()

    def ask(self, question: str, top_k: int = 6, backend: str = "local") -> dict[str, Any]:
        if backend == "local":
            return self.ask_local(question, top_k=top_k)

        if backend == "chroma":
            return self.ask_chroma(question, top_k=top_k)

        raise ValueError(f"Unsupported backend: {backend}")

    def list_sources(self) -> list[dict[str, Any]]:
        documents = load_markdown_documents(self.kb_dir)
        sources = []

        for doc in documents:
            sources.append(
                {
                    "source_file": doc.source_file,
                    "source_path": doc.source_path,
                    "source_type": doc.source_type,
                    "title": doc.metadata.get("title"),
                    "domain": doc.metadata.get("domain"),
                    "scenario": doc.metadata.get("scenario"),
                    "issue_type": doc.metadata.get("issue_type"),
                }
            )

        return sources

    @staticmethod
    def _chroma_response_to_search_results(chroma_response: dict[str, Any]) -> list[SearchResult]:
        docs = chroma_response.get("documents", [[]])[0]
        metas = chroma_response.get("metadatas", [[]])[0]
        distances = chroma_response.get("distances", [[]])[0]
        ids = chroma_response.get("ids", [[]])[0]

        results: list[SearchResult] = []
        for doc, meta, dist, chunk_id in zip(docs, metas, distances, ids):
            score = 1 / (1 + float(dist))
            results.append(
                SearchResult(
                    chunk_id=chunk_id,
                    score=score,
                    text=doc,
                    metadata=meta,
                )
            )

        return results
