from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS_DIR = ROOT / "artifacts"
CHUNKS_JSONL = ARTIFACTS_DIR / "chunks_preview.jsonl"
INDEX_PATH = ARTIFACTS_DIR / "local_vector_index.json"

sys.path.insert(0, str(ROOT))

from app.retrieval import build_local_index


def main() -> int:
    if not CHUNKS_JSONL.exists():
        print("chunks_preview.jsonl not found. Running inspect_chunks.py first...")
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / "inspect_chunks.py")], cwd=str(ROOT))
        if result.returncode != 0:
            print("ERROR: inspect_chunks.py failed.")
            return result.returncode

    index = build_local_index(CHUNKS_JSONL, INDEX_PATH, dimensions=384)

    print("Local vector index built.")
    print(f"Index type: {index['index_type']}")
    print(f"Chunks indexed: {index['chunk_count']}")
    print(f"Dimensions: {index['dimensions']}")
    print(f"Index path: {INDEX_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
