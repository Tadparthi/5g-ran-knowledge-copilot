---
title: Case 008 - Uplink Interference Issue
domain: rf_quality
technology: 5G_NR
scenario: uplink_interference
issue_type: rf_quality_limited
confidence_label: medium_high
primary_kpis:
  - PUSCH SINR
  - PUCCH SINR
  - UL BLER
  - UL throughput
  - RACH completion success rate
---

# Case 008 - Uplink Interference Issue

## Scenario Summary

A cell shows poor uplink performance while downlink RF indicators remain acceptable. RACH and accessibility are also slightly degraded.

## Observed Symptoms

- UL throughput is degraded.
- PUSCH SINR is poor.
- PUCCH SINR is poor.
- UL BLER is elevated.
- RACH completion success is slightly degraded.
- DL SINR and DL throughput are relatively normal.

## Likely Root Cause

The cell is likely uplink-interference limited or uplink-quality limited.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review PUSCH and PUCCH SINR trend.
2. Check UL BLER.
3. Check UL PRB utilization.
4. Review RACH completion.
5. Check interference/noise rise indicators where available.
6. Compare with neighboring cells.

## Safe Recommendation

Recommend UL interference and receiver-path investigation before changing access or PUCCH parameters.

## Guardrail

Do not recommend UL power-control changes without validation and human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
