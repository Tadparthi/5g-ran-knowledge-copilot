from __future__ import annotations

from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "artifacts" / "local_vector_index.json"

sys.path.insert(0, str(ROOT))

from app.retrieval import load_local_index, search_local_index, format_result


DEFAULT_QUERY = "High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?"


def main() -> int:
    parser = argparse.ArgumentParser(description="Test local RAG retrieval.")
    parser.add_argument("query", nargs="?", default=DEFAULT_QUERY)
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--source-type", default=None, choices=[None, "guide", "case", "public_ref"])
    parser.add_argument("--domain", default=None)
    parser.add_argument("--issue-type", default=None)
    args = parser.parse_args()

    if not INDEX_PATH.exists():
        print("local_vector_index.json not found. Running build_local_index.py first...")
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_local_index.py")], cwd=str(ROOT))
        if result.returncode != 0:
            print("ERROR: build_local_index.py failed.")
            return result.returncode

    index = load_local_index(INDEX_PATH)
    results = search_local_index(
        query=args.query,
        index=index,
        top_k=args.top_k,
        source_type=args.source_type,
        domain=args.domain,
        issue_type=args.issue_type,
    )

    print("Local Retrieval Test")
    print("====================")
    print(f"Query: {args.query}")
    print(f"Top K: {args.top_k}")
    if args.source_type or args.domain or args.issue_type:
        print(f"Filters: source_type={args.source_type}, domain={args.domain}, issue_type={args.issue_type}")

    print("\nResults:")
    for i, result in enumerate(results, start=1):
        print(f"\n[{i}] {format_result(result)}")

    print("\nStep 4 local retrieval passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
