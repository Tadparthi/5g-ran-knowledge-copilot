---
title: Case 005 - Too-Late Handover Pattern
domain: mobility
technology: 5G_NR
scenario: too_late_handover
issue_type: mobility_degradation
confidence_label: medium_high
primary_kpis:
  - Handover success rate
  - RACH completion success rate
  - Drop rate
  - SINR
  - Neighbor relation performance
---

# Case 005 - Too-Late Handover Pattern

## Scenario Summary

A source cell shows handover degradation toward one target cell. Users remain on the serving cell until signal quality becomes weak, then fail during mobility.

## Observed Symptoms

- HO success rate is degraded for one source-target relation.
- Drops increase near the border area.
- Serving-cell SINR becomes poor before HO completion.
- Target cell appears stronger in the border region.
- Target RACH completion is mostly normal.

## Likely Root Cause

The pattern suggests too-late handover or source-target mobility parameter imbalance.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review source-target HO success trend.
2. Check target-cell health.
3. Validate border coverage overlap.
4. Review A3/A5 threshold, offset, TTT, and hysteresis assumptions.
5. Check for missing or incorrect neighbor relation.

## Safe Recommendation

Recommend mobility relation review and field validation before parameter changes.

## Guardrail

Do not recommend handover threshold, offset, TTT, or hysteresis changes without human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
