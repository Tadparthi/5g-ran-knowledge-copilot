---
title: Case 007 - Mixed Capacity and RF Quality Issue
domain: mixed
technology: 5G_NR
scenario: mixed_capacity_rf
issue_type: mixed_degradation
confidence_label: medium
primary_kpis:
  - DL PRB utilization
  - Active UE count
  - DL throughput
  - SINR
  - BLER
---

# Case 007 - Mixed Capacity and RF Quality Issue

## Scenario Summary

A 5G NR cell has high PRB utilization and high active UE count during busy hour, but SINR is also poor and BLER is elevated.

## Observed Symptoms

- DL PRB utilization is high.
- Active UE count is high.
- DL throughput is low.
- SINR is poor.
- DL BLER is elevated.
- MCS distribution is low.

## Likely Root Cause

The cell has mixed degradation: capacity pressure and RF-quality limitation.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Separate busy-hour and off-peak analysis.
2. Compare SINR, BLER, and PRB over time.
3. Check MCS distribution.
4. Compare against peer cells.
5. Review cell-edge user distribution.
6. Review traffic demand and retransmission pressure.

## Safe Recommendation

Recommend mixed RCA: investigate RF quality and capacity relief options. Do not issue a single definitive policy action.

## Guardrail

Use requires_approval or blocked_by_guardrail if data is insufficient to select a safe action.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
