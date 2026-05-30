from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any
import csv, json, re
from app.rag_service import RAGService

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def keyword_present(keyword: str, text: str) -> bool:
    k, t = normalize(keyword), normalize(text)
    if k in t:
        return True
    tokens = [tok for tok in re.split(r"[^a-z0-9_]+", k) if len(tok) >= 3]
    if not tokens:
        return False
    required = max(1, int(round(len(tokens) * 0.67)))
    return sum(1 for tok in tokens if tok in t) >= required

def source_matches(expected: str, actual: str) -> bool:
    e = expected.lower().replace("\\", "/")
    a = actual.lower().replace("\\", "/")
    return e in a or a.endswith(e)

@dataclass
class EvalResult:
    id: str
    question: str
    expected_issue: str
    predicted_issue: str
    issue_score: float
    source_score: float
    citation_score: float
    keyword_score: float
    overall_score: float
    matched_sources: list[str]
    missing_sources: list[str]
    matched_keywords: list[str]
    missing_keywords: list[str]
    confidence: str
    answer: str

class RAGEvaluator:
    def __init__(self, root_dir: Path, backend: str = "local", top_k: int = 8):
        self.root_dir = root_dir
        self.backend = backend
        self.top_k = top_k
        self.service = RAGService(root_dir)

    def evaluate_case(self, case: dict[str, Any]) -> EvalResult:
        response = self.service.ask(case["question"], top_k=self.top_k, backend=self.backend)
        answer_text = response.get("answer", "")
        predicted = response.get("likely_issue", "unknown")
        expected = case.get("expected_issue", "unknown")
        acceptable = set(case.get("acceptable_issues", [expected]))
        issue_score = 1.0 if predicted in acceptable else 0.0

        retrieved_sources = [str(x.get("source_path") or x.get("source_file") or "") for x in response.get("retrieved_context", [])]
        citation_sources = [str(x.get("source_path") or x.get("source_file") or "") for x in response.get("citations", [])]

        expected_sources = case.get("expected_sources", [])
        matched_sources = [e for e in expected_sources if any(source_matches(e, a) for a in retrieved_sources)]
        missing_sources = [e for e in expected_sources if e not in matched_sources]
        source_score = len(matched_sources) / len(expected_sources) if expected_sources else 1.0

        citation_matches = [e for e in expected_sources if any(source_matches(e, a) for a in citation_sources)]
        citation_score = len(citation_matches) / len(expected_sources) if expected_sources else 1.0

        answer_plus_context = answer_text + "\n" + "\n".join(x.get("text", "") for x in response.get("retrieved_context", []))
        expected_keywords = case.get("expected_keywords", [])
        matched_keywords = [k for k in expected_keywords if keyword_present(k, answer_plus_context)]
        missing_keywords = [k for k in expected_keywords if k not in matched_keywords]
        keyword_score = len(matched_keywords) / len(expected_keywords) if expected_keywords else 1.0

        overall = 0.30*source_score + 0.25*citation_score + 0.25*keyword_score + 0.20*issue_score

        return EvalResult(
            id=case["id"], question=case["question"], expected_issue=expected, predicted_issue=predicted,
            issue_score=round(issue_score,4), source_score=round(source_score,4),
            citation_score=round(citation_score,4), keyword_score=round(keyword_score,4),
            overall_score=round(overall,4), matched_sources=matched_sources, missing_sources=missing_sources,
            matched_keywords=matched_keywords, missing_keywords=missing_keywords,
            confidence=response.get("confidence",""), answer=answer_text
        )

    def evaluate_dataset(self, dataset: list[dict[str, Any]]) -> list[EvalResult]:
        return [self.evaluate_case(x) for x in dataset]

def summarize_results(results: list[EvalResult]) -> dict[str, Any]:
    if not results:
        return {"case_count": 0}
    def avg(field): return round(sum(getattr(r, field) for r in results) / len(results), 4)
    passed = sum(1 for r in results if r.overall_score >= 0.70)
    strong = sum(1 for r in results if r.overall_score >= 0.85)
    return {
        "case_count": len(results), "pass_threshold": 0.70, "strong_threshold": 0.85,
        "passed_cases": passed, "strong_cases": strong,
        "pass_rate": round(passed/len(results),4), "strong_rate": round(strong/len(results),4),
        "avg_overall_score": avg("overall_score"), "avg_source_score": avg("source_score"),
        "avg_citation_score": avg("citation_score"), "avg_keyword_score": avg("keyword_score"),
        "avg_issue_score": avg("issue_score")
    }

def save_results(results: list[EvalResult], summary: dict[str, Any], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = [asdict(r) for r in results]
    (output_dir / "rag_eval_results.json").write_text(json.dumps({"summary": summary, "results": rows}, indent=2), encoding="utf-8")
    (output_dir / "rag_eval_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with (output_dir / "rag_eval_results.csv").open("w", encoding="utf-8", newline="") as f:
        fields = ["id","expected_issue","predicted_issue","overall_score","source_score","citation_score","keyword_score","issue_score","confidence","missing_sources","missing_keywords","question"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in results:
            w.writerow({
                "id": r.id, "expected_issue": r.expected_issue, "predicted_issue": r.predicted_issue,
                "overall_score": r.overall_score, "source_score": r.source_score, "citation_score": r.citation_score,
                "keyword_score": r.keyword_score, "issue_score": r.issue_score, "confidence": r.confidence,
                "missing_sources": "; ".join(r.missing_sources), "missing_keywords": "; ".join(r.missing_keywords),
                "question": r.question
            })
