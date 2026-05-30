from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.retrieval import build_local_index, load_local_index, search_local_index


def test_local_index_builds_and_searches(tmp_path):
    chunks_path = ROOT / "artifacts" / "chunks_preview.jsonl"
    if not chunks_path.exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "inspect_chunks.py")], cwd=str(ROOT), check=True)

    index_path = tmp_path / "local_vector_index.json"
    index = build_local_index(chunks_path, index_path)
    assert index["chunk_count"] > 0

    loaded = load_local_index(index_path)
    results = search_local_index(
        "high PRB high active UE acceptable SINR low throughput capacity bound",
        loaded,
        top_k=3,
    )
    assert len(results) == 3
    assert all(r.score >= 0 for r in results)
    assert all(r.metadata.get("source_file") for r in results)
