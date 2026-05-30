from pathlib import Path
import json, sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app.evals import RAGEvaluator, summarize_results

def test_eval_dataset_loads():
    dataset = json.loads((ROOT / "evals" / "rag_eval_dataset.json").read_text(encoding="utf-8"))
    assert len(dataset) >= 25
    assert all("question" in row for row in dataset)

def test_eval_subset_runs():
    dataset = json.loads((ROOT / "evals" / "rag_eval_dataset.json").read_text(encoding="utf-8"))[:3]
    evaluator = RAGEvaluator(ROOT, backend="local", top_k=8)
    results = evaluator.evaluate_dataset(dataset)
    summary = summarize_results(results)
    assert len(results) == 3
    assert 0 <= summary["avg_overall_score"] <= 1
