from __future__ import annotations
from pathlib import Path
import argparse, json, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "evals" / "rag_eval_dataset.json"
OUTPUT_DIR = ROOT / "artifacts" / "evals"
sys.path.insert(0, str(ROOT))

from app.evals import RAGEvaluator, summarize_results, save_results

def ensure_index():
    if (ROOT / "artifacts" / "local_vector_index.json").exists():
        return
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_local_index.py")], cwd=str(ROOT))
    if result.returncode != 0:
        raise RuntimeError("build_local_index.py failed")

def main() -> int:
    parser = argparse.ArgumentParser(description="Run RAG evaluation suite.")
    parser.add_argument("--dataset", default=str(DATASET_PATH))
    parser.add_argument("--backend", default="local", choices=["local","chroma"])
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument("--fail-under", type=float, default=0.30)
    args = parser.parse_args()

    if args.backend == "local":
        ensure_index()

    dataset = json.loads(Path(args.dataset).read_text(encoding="utf-8"))
    evaluator = RAGEvaluator(ROOT, backend=args.backend, top_k=args.top_k)
    results = evaluator.evaluate_dataset(dataset)
    summary = summarize_results(results)
    save_results(results, summary, OUTPUT_DIR)

    print("RAG Evaluation Summary")
    print("======================")
    for key in ["case_count","avg_overall_score","avg_source_score","avg_citation_score","avg_keyword_score","avg_issue_score","pass_rate","strong_rate"]:
        print(f"{key}: {summary.get(key)}")

    print("\nLowest scoring cases:")
    for r in sorted(results, key=lambda x: x.overall_score)[:5]:
        print(f"- {r.id}: overall={r.overall_score}, expected={r.expected_issue}, predicted={r.predicted_issue}, missing_sources={r.missing_sources}, missing_keywords={r.missing_keywords}")

    print("\nArtifacts written:")
    print(f"- {OUTPUT_DIR / 'rag_eval_results.json'}")
    print(f"- {OUTPUT_DIR / 'rag_eval_results.csv'}")
    print(f"- {OUTPUT_DIR / 'rag_eval_summary.json'}")

    if summary["avg_overall_score"] < args.fail_under:
        print(f"\nERROR: average score {summary['avg_overall_score']} is below fail-under {args.fail_under}.")
        return 1

    print("\nStep 8 RAG evals passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
