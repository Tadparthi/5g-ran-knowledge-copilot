from __future__ import annotations

from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CHROMA_DIR = ROOT / "vector_store" / "chroma"

sys.path.insert(0, str(ROOT))

from app.retrieval.chroma_index import query_chroma


DEFAULT_QUERY = "What causes PUCCH utilization to become high during busy hour?"


def main() -> int:
    parser = argparse.ArgumentParser(description="Test ChromaDB retrieval.")
    parser.add_argument("query", nargs="?", default=DEFAULT_QUERY)
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    if not CHROMA_DIR.exists():
        print("Chroma index not found. Running build_chroma_index.py first...")
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_chroma_index.py")], cwd=str(ROOT))
        if result.returncode != 0:
            return result.returncode

    try:
        results = query_chroma(CHROMA_DIR, args.query, top_k=args.top_k)
    except ImportError as exc:
        print(str(exc))
        print("\nInstall optional dependency:")
        print("pip install chromadb")
        return 1

    print("Chroma Retrieval Test")
    print("=====================")
    print(f"Query: {args.query}")

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for i, (doc, meta, dist) in enumerate(zip(docs, metas, distances), start=1):
        preview = " ".join(doc.split())
        if len(preview) > 360:
            preview = preview[:360].rstrip() + "..."

        print(f"\n[{i}] distance={dist:.4f}")
        print(f"source={meta.get('source_path')} | type={meta.get('source_type')} | domain={meta.get('domain')}")
        print(f"heading={meta.get('heading')}")
        print(preview)

    print("\nStep 4 Chroma retrieval passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
