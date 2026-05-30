---
title: O-RAN Policy Guardrails
domain: O-RAN rApp and A1 Policy
document_type: guardrail
intended_use: RAG retrieval for policy safety, provenance, and human approval
keywords:
  - O-RAN
  - rApp
  - A1 policy
  - guardrails
  - human approval
  - Non-RT RIC
  - policy writer
---

# O-RAN Policy Guardrails

## Purpose

This document defines guardrails for GNT-generated policy recommendations.

The Global Network Twin rApp may generate policy guidance, but live-impacting policy actions should not be executed automatically in this portfolio implementation.

---

## Policy output principles

Every policy recommendation should include:

- affected cell or site
- issue type
- KPI evidence
- retrieved guidance
- recommended action
- confidence
- expected impact
- risk level
- human review requirement
- policy status
- provenance

---

## Required fields

A safe GNT policy recommendation should include:

```json
{
  "affected_cell": "cell_A",
  "primary_issue": "capacity_bound",
  "evidence": [],
  "retrieved_guidance": [],
  "recommended_action": "",
  "confidence": "high|medium|low",
  "risk_level": "low|medium|high",
  "human_review_required": true,
  "policy_status": "requires_approval|informational_only|blocked_by_guardrail|approved_for_mock_publish",
  "provenance": {
    "kpi_snapshot_id": "",
    "knowledge_sources": [],
    "model_version": "",
    "workflow": []
  }
}
```

---

## Human approval required

Human approval is required when:

- action affects live RAN behavior
- action modifies or recommends configuration
- confidence is medium or low
- data is incomplete
- root cause is mixed or ambiguous
- action involves A1 policy guidance
- action could shift traffic between cells
- action could affect accessibility, mobility, or user experience
- action involves capacity expansion or refarming

---

## Informational-only outputs

The policy can be `informational_only` when:

- the output is a diagnosis
- no configuration action is recommended
- the output is a report summary
- recommendation is to collect more data
- recommendation is manual investigation only

---

## Requires approval

Use `requires_approval` when:

- recommended action may eventually affect network configuration
- GNT is producing mock A1 policy output
- planner recommends load balancing, refarming, carrier addition, neighbor update, or parameter review
- action is valid but should not be autonomous

---

## Blocked by guardrail

Use `blocked_by_guardrail` when:

- evidence is insufficient
- requested action is unsafe
- root cause is contradictory
- proposed action does not match KPI evidence
- action exceeds rApp scope
- user asks for direct live-network execution
- recommendation would be based only on LLM guesswork

---

## Approved for mock publish

Use `approved_for_mock_publish` only when:

- this is a simulated or lab environment
- no real network is impacted
- all required fields are present
- evidence supports recommendation
- human approval has been simulated or explicitly provided

---

## Example: capacity-bound policy recommendation

```json
{
  "affected_cell": "cell_A",
  "primary_issue": "capacity_bound",
  "evidence": [
    "DL PRB utilization is high",
    "Active UE count is high",
    "DL UE throughput is degraded",
    "SINR is acceptable"
  ],
  "retrieved_guidance": [
    "High PRB with acceptable SINR usually indicates capacity-bound degradation.",
    "Capacity-relief actions include carrier addition, refarming, sector split, load balancing, or traffic steering."
  ],
  "recommended_action": "Evaluate carrier addition, refarming, or sector split for busy-hour capacity relief.",
  "confidence": "high",
  "risk_level": "medium",
  "human_review_required": true,
  "policy_status": "requires_approval"
}
```

---

## Unsafe recommendation examples

Unsafe:

`Automatically change handover thresholds on the live network.`

Reason:
- live configuration impact
- requires engineer review
- may affect mobility stability

Unsafe:

`Publish A1 policy immediately to reduce load.`

Reason:
- live-impacting action
- requires approval and validation

Unsafe:

`Increase power to improve throughput.`

Reason:
- may increase interference
- not supported without RF evidence
- requires coverage and neighbor analysis

---

## Provenance requirement

The policy writer should include provenance:

- KPI data source
- scenario name
- affected cell
- selected agent path
- retrieved playbook files
- simulation assumptions
- model/version if applicable
- timestamp if available

This allows the output to be audited later.

---

## Agent behavior rule

The GNT agent should not act like an autonomous network controller.

It should act like a recommendation system:

- diagnose
- explain
- simulate where possible
- recommend
- generate mock policy
- require human approval
