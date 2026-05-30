---
title: GNT Agent Response Templates
domain: AI Agent Output Design
document_type: template
intended_use: RAG retrieval for standardized agent responses
keywords:
  - agent response
  - JSON output
  - policy writer
  - diagnosis
  - evidence
  - confidence
---

# GNT Agent Response Templates

## Purpose

This document defines standard response structures for GNT agents.

The agent should use these templates to produce consistent, auditable outputs.

---

## RCA summary template

```json
{
  "scenario_name": "",
  "affected_cell": "",
  "primary_issue": "",
  "secondary_issue": "",
  "confidence": "high|medium|low",
  "evidence": [
    {
      "kpi": "",
      "observed_value": "",
      "interpretation": ""
    }
  ],
  "retrieved_guidance": [
    {
      "source": "",
      "section": "",
      "summary": ""
    }
  ],
  "recommended_next_steps": [],
  "human_review_required": true,
  "policy_status": "informational_only|requires_approval|blocked_by_guardrail|approved_for_mock_publish"
}
```

---

## Capacity-bound response example

```json
{
  "scenario_name": "congested_cell",
  "affected_cell": "cell_A",
  "primary_issue": "capacity_bound",
  "secondary_issue": null,
  "confidence": "high",
  "evidence": [
    {
      "kpi": "DL PRB utilization",
      "observed_value": "high",
      "interpretation": "Scheduler resources are heavily consumed."
    },
    {
      "kpi": "Active UE count",
      "observed_value": "high",
      "interpretation": "Many users are sharing available resources."
    },
    {
      "kpi": "SINR",
      "observed_value": "acceptable",
      "interpretation": "RF quality does not appear to be the primary bottleneck."
    },
    {
      "kpi": "DL UE throughput",
      "observed_value": "low",
      "interpretation": "User experience is degraded under load."
    }
  ],
  "retrieved_guidance": [
    {
      "source": "04_capacity_bound_guide.md",
      "section": "Primary evidence",
      "summary": "High PRB, high active UE count, low throughput, and acceptable RF quality support capacity-bound diagnosis."
    },
    {
      "source": "03_oran_policy_guardrails.md",
      "section": "Human approval required",
      "summary": "Live-impacting capacity or policy recommendations require human approval."
    }
  ],
  "recommended_next_steps": [
    "Review busy-hour capacity trend.",
    "Compare neighbor-cell load.",
    "Evaluate carrier addition, refarming, sector split, or load balancing."
  ],
  "human_review_required": true,
  "policy_status": "requires_approval"
}
```

---

## RF-quality response example

```json
{
  "scenario_name": "rf_degraded_cell",
  "affected_cell": "cell_B",
  "primary_issue": "rf_quality_limited",
  "confidence": "medium",
  "evidence": [
    {
      "kpi": "SINR/CQI",
      "observed_value": "poor",
      "interpretation": "Downlink quality appears degraded."
    },
    {
      "kpi": "BLER",
      "observed_value": "high",
      "interpretation": "Retransmission pressure is elevated."
    },
    {
      "kpi": "PRB utilization",
      "observed_value": "not severely high",
      "interpretation": "Capacity pressure alone does not explain the issue."
    }
  ],
  "recommended_next_steps": [
    "Validate coverage and interference conditions.",
    "Review affected area and peer-cell behavior.",
    "Check antenna footprint, overshooting, and neighbor interaction."
  ],
  "human_review_required": true,
  "policy_status": "requires_approval"
}
```

---

## Guardrail blocked response example

```json
{
  "scenario_name": "ambiguous_cell",
  "affected_cell": "cell_C",
  "primary_issue": "unknown",
  "confidence": "low",
  "evidence": [
    {
      "kpi": "DL throughput",
      "observed_value": "low",
      "interpretation": "Throughput is degraded, but supporting KPI evidence is insufficient."
    }
  ],
  "recommended_next_steps": [
    "Collect PRB utilization, active UE count, SINR/CQI, BLER, accessibility, and mobility KPIs.",
    "Do not generate policy action until diagnosis confidence improves."
  ],
  "human_review_required": true,
  "policy_status": "blocked_by_guardrail"
}
```

---

## Natural-language executive summary template

Use this when generating reports:

`<affected_cell> appears to be <primary_issue> with <confidence> confidence. The main evidence is <evidence summary>. Retrieved engineering guidance supports this interpretation because <guidance summary>. Recommended next step is <action>. Human approval is <required/not required> because <guardrail reason>.`

---

## Interview explanation

A strong explanation for interviews:

`The GNT agent does not rely only on the LLM's general knowledge. It retrieves relevant engineering guidance from a curated telecom playbook, combines it with KPI evidence, applies O-RAN policy guardrails, and then generates a structured recommendation with provenance and human approval status.`
