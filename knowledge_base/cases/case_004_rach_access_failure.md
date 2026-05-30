---
title: Case 004 - RACH and Accessibility Failure
domain: accessibility
technology: 5G_NR
scenario: rach_access_failure
issue_type: accessibility_or_rach_degradation
confidence_label: high
primary_kpis:
  - RACH completion success rate
  - Accessibility
  - RRC setup success
  - PUSCH SINR
  - PUCCH SINR
---

# Case 004 - RACH and Accessibility Failure

## Scenario Summary

A 5G NR cell has degraded accessibility and poor RACH completion. Users experience problems establishing service, especially during busy periods.

## Observed Symptoms

- RACH completion success rate is low.
- Accessibility KPI is degraded.
- RRC setup success is slightly degraded.
- PUSCH SINR is poor during affected periods.
- PUCCH SINR is unstable.
- Cell availability is normal.

## Likely Root Cause

The cell has RACH/accessibility degradation, likely influenced by uplink quality and access load.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review RACH completion trend.
2. Review access attempt volume.
3. Check PUSCH and PUCCH SINR.
4. Check UL interference.
5. Review PRACH configuration assumptions.
6. Determine whether failures occur during initial access or handover access.

## Safe Recommendation

Recommend access and uplink quality investigation before PRACH or access parameter changes.

## Guardrail

Do not recommend PRACH, root sequence, or access-resource changes without human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
