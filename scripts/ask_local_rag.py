from __future__ import annotations

from pathlib import Path
import argparse
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "artifacts" / "local_vector_index.json"

sys.path.insert(0, str(ROOT))

from app.retrieval import load_local_index, search_local_index
from app.generation import generate_grounded_answer


DEFAULT_QUESTION = "High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?"


def ensure_index() -> None:
    if INDEX_PATH.exists():
        return

    print("local_vector_index.json not found. Building local index first...")
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_local_index.py")], cwd=str(ROOT))
    if result.returncode != 0:
        raise RuntimeError("build_local_index.py failed")


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask the local RAG system a telecom question.")
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument("--top-k", type=int, default=6)
    parser.add_argument("--json", action="store_true", help="Print full JSON response")
    args = parser.parse_args()

    ensure_index()

    index = load_local_index(INDEX_PATH)
    results = search_local_index(args.question, index, top_k=args.top_k)
    rag_answer = generate_grounded_answer(args.question, results)

    if args.json:
        print(json.dumps(rag_answer.to_dict(), indent=2, ensure_ascii=False))
        return 0

    print("5G RAN Knowledge Copilot - Local RAG Answer")
    print("===========================================")
    print(f"Question: {rag_answer.question}\n")
    print(rag_answer.answer)

    print("\nCitations:")
    for citation in rag_answer.citations:
        print(
            f"[{citation.citation_id}] {citation.source_path} "
            f"-> {citation.heading} "
            f"(type={citation.source_type}, score={citation.score})"
        )

    print("\nRetrieved context preview:")
    for item in rag_answer.retrieved_context[:3]:
        print("\n---")
        print(f"{item['source_path']} -> {item['heading']} | score={item['score']}")
        print(item["text"])

    print("\nStep 5 local RAG answer passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
