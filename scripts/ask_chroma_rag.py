from __future__ import annotations

from pathlib import Path
import argparse
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CHROMA_DIR = ROOT / "vector_store" / "chroma"

sys.path.insert(0, str(ROOT))

from app.retrieval.chroma_index import query_chroma
from app.retrieval.local_vector_index import SearchResult
from app.generation import generate_grounded_answer


DEFAULT_QUESTION = "Why is PUCCH utilization high during busy hour?"


def ensure_chroma_index() -> None:
    if CHROMA_DIR.exists():
        return

    print("Chroma index not found. Building Chroma index first...")
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_chroma_index.py")], cwd=str(ROOT))
    if result.returncode != 0:
        raise RuntimeError("build_chroma_index.py failed")


def chroma_results_to_search_results(chroma_response: dict) -> list[SearchResult]:
    docs = chroma_response.get("documents", [[]])[0]
    metas = chroma_response.get("metadatas", [[]])[0]
    distances = chroma_response.get("distances", [[]])[0]
    ids = chroma_response.get("ids", [[]])[0]

    results = []
    for doc, meta, dist, chunk_id in zip(docs, metas, distances, ids):
        # Chroma distance is lower-is-better. Convert to simple higher-is-better score.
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask the Chroma-backed RAG system a telecom question.")
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument("--top-k", type=int, default=6)
    parser.add_argument("--json", action="store_true", help="Print full JSON response")
    args = parser.parse_args()

    try:
        ensure_chroma_index()
        response = query_chroma(CHROMA_DIR, args.question, top_k=args.top_k)
    except ImportError as exc:
        print(str(exc))
        print("\nInstall optional dependency:")
        print("pip install -r requirements-optional-chroma.txt")
        return 1

    results = chroma_results_to_search_results(response)
    rag_answer = generate_grounded_answer(args.question, results)

    if args.json:
        print(json.dumps(rag_answer.to_dict(), indent=2, ensure_ascii=False))
        return 0

    print("5G RAN Knowledge Copilot - Chroma RAG Answer")
    print("============================================")
    print(f"Question: {rag_answer.question}\n")
    print(rag_answer.answer)

    print("\nCitations:")
    for citation in rag_answer.citations:
        print(
            f"[{citation.citation_id}] {citation.source_path} "
            f"-> {citation.heading} "
            f"(type={citation.source_type}, score={citation.score})"
        )

    print("\nStep 5 Chroma RAG answer passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
