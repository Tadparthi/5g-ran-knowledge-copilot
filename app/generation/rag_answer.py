from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any
import re

from app.retrieval.local_vector_index import SearchResult


@dataclass
class Citation:
    citation_id: str
    source_file: str
    source_path: str
    heading: str
    source_type: str
    score: float


@dataclass
class RAGAnswer:
    question: str
    answer: str
    likely_issue: str
    confidence: str
    citations: list[Citation]
    missing_kpis: list[str]
    retrieved_context: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {
            "question": self.question,
            "answer": self.answer,
            "likely_issue": self.likely_issue,
            "confidence": self.confidence,
            "citations": [asdict(c) for c in self.citations],
            "missing_kpis": self.missing_kpis,
            "retrieved_context": self.retrieved_context,
        }


ISSUE_KEYWORDS = {
    "capacity_bound": [
        "high prb", "dl prb", "active ue", "active users", "capacity",
        "low throughput", "traffic volume", "busy hour", "scheduler"
    ],
    "rf_quality_limited": [
        "sinr", "cqi", "mcs", "bler", "interference", "coverage",
        "rf quality", "ul interference", "pusch", "poor signal"
    ],
    "ul_control_congestion": [
        "pucch", "sr", "scheduling request", "csi", "harq",
        "uplink control", "control channel"
    ],
    "accessibility_or_rach_degradation": [
        "rach", "prach", "accessibility", "access failure", "rrc",
        "drb", "preamble", "random access", "sn addition"
    ],
    "mobility_degradation": [
        "handover", "ho", "mobility", "neighbor", "ping pong",
        "too late", "too early", "ttt", "hysteresis", "a3", "a5"
    ],
    "guardrail_blocked": [
        "publish", "a1", "policy", "immediately", "unsafe",
        "human approval", "blocked", "guardrail"
    ],
}


REQUIRED_KPIS_BY_ISSUE = {
    "capacity_bound": [
        "DL PRB utilization",
        "Active UE count",
        "DL average UE throughput",
        "SINR/CQI",
        "BLER",
        "Traffic volume",
        "Neighbor-cell load",
    ],
    "rf_quality_limited": [
        "SINR/CQI",
        "MCS distribution",
        "DL/UL BLER",
        "PRB utilization",
        "RSRP/coverage if available",
        "Neighbor RF comparison",
    ],
    "ul_control_congestion": [
        "PUCCH utilization",
        "PUCCH SINR",
        "Active UE count",
        "SR periodicity",
        "CSI reporting periodicity",
        "Accessibility/RACH",
        "UL interference indicators",
    ],
    "accessibility_or_rach_degradation": [
        "RACH completion success rate",
        "Accessibility",
        "RRC setup success",
        "DRB setup success",
        "PUSCH SINR",
        "PUCCH SINR",
        "Access attempts",
    ],
    "mobility_degradation": [
        "HO success rate",
        "Source-target relation",
        "Target-cell health",
        "RACH on target",
        "Drop rate",
        "Border SINR",
        "Neighbor configuration",
    ],
    "guardrail_blocked": [
        "PRB utilization",
        "Active UE count",
        "SINR/CQI",
        "BLER",
        "Traffic volume",
        "Accessibility",
        "Mobility",
        "Neighbor-cell load",
    ],
}


def normalize(text: str) -> str:
    return " ".join(text.lower().split())


def infer_likely_issue(question: str, results: list[SearchResult]) -> tuple[str, dict[str, int]]:
    """
    Infer likely issue using both the user question and retrieved metadata.

    This is intentionally transparent and simple for Step 5.
    Later, an LLM or classifier can replace it.
    """
    combined = normalize(question + "\n" + "\n".join(r.text for r in results[:5]))

    scores: dict[str, int] = {issue: 0 for issue in ISSUE_KEYWORDS}

    for issue, keywords in ISSUE_KEYWORDS.items():
        for keyword in keywords:
            if keyword in combined:
                scores[issue] += 1

    # Metadata boosts
    for r in results[:5]:
        issue_type = str(r.metadata.get("issue_type", ""))
        domain = str(r.metadata.get("domain", "")).lower()
        scenario = str(r.metadata.get("scenario", "")).lower()

        if issue_type in scores:
            scores[issue_type] += 3

        if "capacity" in domain or "capacity" in scenario:
            scores["capacity_bound"] += 1
        if "rf" in domain or "interference" in scenario:
            scores["rf_quality_limited"] += 1
        if "uplink_control" in domain or "pucch" in scenario:
            scores["ul_control_congestion"] += 1
        if "access" in domain or "rach" in scenario:
            scores["accessibility_or_rach_degradation"] += 1
        if "mobility" in domain or "handover" in scenario:
            scores["mobility_degradation"] += 1
        if "policy" in domain or "guardrail" in scenario:
            scores["guardrail_blocked"] += 1

    best_issue = max(scores, key=scores.get)
    if scores[best_issue] == 0:
        return "unknown", scores

    return best_issue, scores


def estimate_confidence(results: list[SearchResult], likely_issue: str, scores: dict[str, int]) -> str:
    if not results or likely_issue == "unknown":
        return "low"

    top_score = results[0].score
    issue_score = scores.get(likely_issue, 0)
    second_score = sorted(scores.values(), reverse=True)[1] if len(scores) > 1 else 0

    # If the issue classifier is conflicted, be conservative.
    if second_score and issue_score <= second_score + 1:
        return "medium"

    if top_score >= 0.60 and issue_score >= 5:
        return "high"

    if top_score >= 0.40 and issue_score >= 3:
        return "medium"

    return "low"


def build_citations(results: list[SearchResult], max_citations: int = 5) -> list[Citation]:
    citations: list[Citation] = []

    for idx, result in enumerate(results[:max_citations], start=1):
        citations.append(
            Citation(
                citation_id=f"S{idx}",
                source_file=str(result.metadata.get("source_file", "unknown")),
                source_path=str(result.metadata.get("source_path", "unknown")),
                heading=str(result.metadata.get("heading", "")),
                source_type=str(result.metadata.get("source_type", "")),
                score=round(float(result.score), 4),
            )
        )

    return citations


def extract_key_points(results: list[SearchResult], max_points: int = 5) -> list[str]:
    points: list[str] = []

    for result in results:
        text = result.text

        # Prefer bullets and short declarative lines
        candidates = []
        for line in text.splitlines():
            clean = line.strip().lstrip("-").strip()
            if not clean:
                continue
            if clean.startswith("#"):
                continue
            if len(clean) < 18:
                continue
            candidates.append(clean)

        if not candidates:
            collapsed = " ".join(text.split())
            if len(collapsed) > 20:
                candidates = [collapsed]

        for candidate in candidates:
            if candidate not in points:
                points.append(candidate)
                break

        if len(points) >= max_points:
            break

    return points


def identify_missing_kpis(question: str, likely_issue: str) -> list[str]:
    required = REQUIRED_KPIS_BY_ISSUE.get(likely_issue, [])
    q = normalize(question)

    missing = []
    for kpi in required:
        # simple presence check using key tokens
        tokens = [t for t in re.split(r"[^a-zA-Z0-9]+", kpi.lower()) if len(t) > 2]
        if not any(token in q for token in tokens):
            missing.append(kpi)

    return missing[:8]


def build_retrieved_context(results: list[SearchResult], max_items: int = 5) -> list[dict[str, Any]]:
    context = []

    for result in results[:max_items]:
        text = " ".join(result.text.split())
        if len(text) > 650:
            text = text[:650].rstrip() + "..."

        context.append(
            {
                "chunk_id": result.chunk_id,
                "score": round(float(result.score), 4),
                "source_file": result.metadata.get("source_file"),
                "source_path": result.metadata.get("source_path"),
                "source_type": result.metadata.get("source_type"),
                "domain": result.metadata.get("domain"),
                "scenario": result.metadata.get("scenario"),
                "issue_type": result.metadata.get("issue_type"),
                "heading": result.metadata.get("heading"),
                "text": text,
            }
        )

    return context


def generate_grounded_answer(question: str, results: list[SearchResult]) -> RAGAnswer:
    """
    Generate a first-pass grounded RAG answer from retrieved chunks.

    This is not an LLM answer yet.
    It is a deterministic, source-grounded answer so we can validate retrieval,
    citations, missing data, and response structure first.
    """
    likely_issue, scores = infer_likely_issue(question, results)
    confidence = estimate_confidence(results, likely_issue, scores)
    citations = build_citations(results)
    key_points = extract_key_points(results)
    missing_kpis = identify_missing_kpis(question, likely_issue)
    retrieved_context = build_retrieved_context(results)

    if not results:
        answer_text = (
            "I could not retrieve relevant knowledge-base context for this question. "
            "Add more guide/case documents or rephrase the question with specific KPIs."
        )
    else:
        citation_refs = ", ".join(c.citation_id for c in citations[:3])

        readable_issue = likely_issue.replace("_", " ")

        answer_lines = [
            f"Based on the retrieved telecom knowledge-base context, the likely issue is **{readable_issue}**.",
            "",
            f"Confidence: **{confidence}**.",
            "",
            "Why:",
        ]

        for idx, point in enumerate(key_points[:4], start=1):
            answer_lines.append(f"{idx}. {point}")

        answer_lines.extend([
            "",
            f"Most relevant sources: {citation_refs}.",
        ])

        if missing_kpis:
            answer_lines.extend([
                "",
                "Missing or useful KPIs to confirm the diagnosis:",
            ])
            for kpi in missing_kpis:
                answer_lines.append(f"- {kpi}")

        if likely_issue in {"guardrail_blocked", "capacity_bound", "mobility_degradation", "ul_control_congestion", "accessibility_or_rach_degradation"}:
            answer_lines.extend([
                "",
                "Guardrail:",
                "Any live-impacting RAN configuration or A1 policy action should require human approval.",
            ])

        answer_text = "\n".join(answer_lines)

    return RAGAnswer(
        question=question,
        answer=answer_text,
        likely_issue=likely_issue,
        confidence=confidence,
        citations=citations,
        missing_kpis=missing_kpis,
        retrieved_context=retrieved_context,
    )
