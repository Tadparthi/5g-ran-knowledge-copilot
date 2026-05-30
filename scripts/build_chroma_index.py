from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS_DIR = ROOT / "artifacts"
CHUNKS_JSONL = ARTIFACTS_DIR / "chunks_preview.jsonl"
CHROMA_DIR = ROOT / "vector_store" / "chroma"

sys.path.insert(0, str(ROOT))

from app.retrieval.chroma_index import build_chroma_index


def main() -> int:
    if not CHUNKS_JSONL.exists():
        print("chunks_preview.jsonl not found. Running inspect_chunks.py first...")
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "inspect_chunks.py")], cwd=str(ROOT))
        if result.returncode != 0:
            return result.returncode

    try:
        info = build_chroma_index(CHUNKS_JSONL, CHROMA_DIR)
    except ImportError as exc:
        print(str(exc))
        print("\nInstall optional dependency:")
        print("pip install chromadb")
        return 1

    print("ChromaDB index built.")
    print(f"Collection: {info['collection_name']}")
    print(f"Chunks indexed: {info['count']}")
    print(f"Persist directory: {Path(info['persist_dir']).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
