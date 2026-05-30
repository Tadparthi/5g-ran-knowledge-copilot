from __future__ import annotations

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.rag_service import RAGService


def main() -> int:
    service = RAGService(ROOT)

    print("Testing RAGService directly...")
    print("Sources:", len(service.list_sources()))

    response = service.ask(
        question="High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?",
        top_k=6,
        backend="local",
    )

    print("\nAnswer:")
    print(response["answer"])

    print("\nCitations:")
    for citation in response["citations"]:
        print(f"- {citation['citation_id']}: {citation['source_path']} -> {citation['heading']}")

    print("\nDirect API service test passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
