from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.retrieval import build_local_index, load_local_index, search_local_index
from app.generation import generate_grounded_answer


def test_grounded_answer_generates():
    chunks_path = ROOT / "artifacts" / "chunks_preview.jsonl"
    if not chunks_path.exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "inspect_chunks.py")], cwd=str(ROOT), check=True)

    index_path = ROOT / "artifacts" / "local_vector_index.json"
    if not index_path.exists():
        build_local_index(chunks_path, index_path)

    index = load_local_index(index_path)
    results = search_local_index(
        "high DL PRB high active UE acceptable SINR low throughput likely issue",
        index,
        top_k=6,
    )
    answer = generate_grounded_answer(
        "High DL PRB, high active UE, acceptable SINR, low throughput. What is the issue?",
        results,
    )

    assert answer.answer
    assert answer.citations
    assert answer.likely_issue in {
        "capacity_bound",
        "mixed_degradation",
        "rf_quality_limited",
        "ul_control_congestion",
        "accessibility_or_rach_degradation",
        "mobility_degradation",
        "guardrail_blocked",
        "unknown",
    }
