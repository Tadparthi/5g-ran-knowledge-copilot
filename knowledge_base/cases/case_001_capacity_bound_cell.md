---
title: Case 001 - Capacity-Bound Cell During Busy Hour
domain: capacity
technology: 5G_NR
scenario: capacity_bound
issue_type: capacity_bound
confidence_label: high
primary_kpis:
  - DL PRB utilization
  - Active UE count
  - DL average UE throughput
  - SINR
  - DL traffic volume
---

# Case 001 - Capacity-Bound Cell During Busy Hour

## Scenario Summary

A 5G NR macro cell shows severe downlink throughput degradation during evening busy hour. The pattern repeats across multiple days.

## Observed Symptoms

- DL PRB utilization is consistently above 90 percent during busy hour.
- Active UE count is high compared with peer cells.
- DL average UE throughput drops sharply during busy hour.
- Mean SINR remains acceptable.
- Cell availability and accessibility are mostly stable.

## Likely Root Cause

The cell is capacity-bound. Radio resource contention is the primary bottleneck, not RF quality.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Compare busy-hour PRB utilization against off-peak.
2. Compare active UE count against peer cells.
3. Review DL/UL traffic volume.
4. Check SINR, CQI, MCS, and BLER.
5. Review neighbor-cell load and possible offload layers.

## Safe Recommendation

Recommend capacity planning review for carrier addition, spectrum refarming, sector split, load balancing, or traffic steering.

## Guardrail

Do not recommend live load-balancing or traffic-steering policy changes without human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
