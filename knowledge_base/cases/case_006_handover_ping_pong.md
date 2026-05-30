---
title: Case 006 - Handover Ping-Pong Between Neighbor Cells
domain: mobility
technology: 5G_NR
scenario: ping_pong_handover
issue_type: mobility_degradation
confidence_label: medium_high
primary_kpis:
  - Handover attempts
  - Handover success rate
  - Ping-pong count
  - Throughput
  - SINR
---

# Case 006 - Handover Ping-Pong Between Neighbor Cells

## Scenario Summary

Users frequently move back and forth between two neighboring cells, causing signaling load and unstable throughput.

## Observed Symptoms

- Handover attempts are high between two cells.
- Ping-pong behavior is observed.
- HO success rate may remain acceptable, but user experience is unstable.
- Throughput fluctuates near the border.
- SINR difference between source and target is small.

## Likely Root Cause

The issue is likely mobility instability caused by excessive overlap, aggressive mobility parameters, or unstable dominance.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review bidirectional HO attempts.
2. Check ping-pong counters if available.
3. Review overlap area and dominance.
4. Review hysteresis and TTT assumptions.
5. Check load-balancing settings.
6. Validate neighbor relation and RF footprint.

## Safe Recommendation

Recommend mobility and RF overlap review before parameter tuning.

## Guardrail

Do not recommend live mobility parameter changes without approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
