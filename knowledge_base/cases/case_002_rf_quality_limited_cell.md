---
title: Case 002 - RF Quality Limited Cell
domain: rf_quality
technology: 5G_NR
scenario: rf_quality_limited
issue_type: rf_quality_limited
confidence_label: high
primary_kpis:
  - SINR
  - CQI
  - MCS
  - BLER
  - DL average UE throughput
---

# Case 002 - RF Quality Limited Cell

## Scenario Summary

A 5G NR cell shows low throughput throughout the day, not just during busy hour. PRB utilization is moderate, but SINR and CQI are poor.

## Observed Symptoms

- DL average UE throughput is low.
- Mean SINR is poor.
- CQI is low.
- MCS distribution is shifted toward lower values.
- DL BLER is elevated.
- DL PRB utilization is moderate, not extremely high.

## Likely Root Cause

The cell is RF-quality limited. Poor SINR and elevated BLER indicate coverage or interference problems.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review SINR and CQI distribution.
2. Review MCS distribution.
3. Review DL and UL BLER.
4. Check cell-edge user concentration.
5. Compare with neighbor cells.
6. Validate using drive-test, MDT, or UE traces if available.

## Safe Recommendation

Recommend RF coverage and interference investigation before capacity expansion.

## Guardrail

Do not recommend tilt, power, PCI, or SSB changes without human approval and field validation.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
