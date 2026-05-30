---
title: Case 009 - NSA Secondary Node Addition Failure
domain: accessibility
technology: 5G_NR
scenario: nsa_sn_addition_failure
issue_type: accessibility_or_rach_degradation
confidence_label: medium
primary_kpis:
  - NSA SN addition failure rate
  - NSA SN reconfiguration success rate
  - Accessibility
  - NR coverage
  - LTE anchor health
---

# Case 009 - NSA Secondary Node Addition Failure

## Scenario Summary

An NSA cluster shows increased NR secondary node addition failures while LTE anchor performance remains mostly stable.

## Observed Symptoms

- NSA SN addition failure rate increases.
- NSA SN reconfiguration success rate degrades.
- NR accessibility is degraded.
- LTE anchor availability is normal.
- NR coverage may be weak or unstable.
- Failures are concentrated in a subset of NR cells.

## Likely Root Cause

The issue may be NR secondary-node access, configuration, or coverage related rather than a broad LTE anchor outage.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Check LTE anchor health.
2. Check affected NR target-cell availability.
3. Review NR RACH/accessibility.
4. Check NR coverage and SINR.
5. Review SN addition and reconfiguration trend.
6. Check whether failures are cell-specific or cluster-wide.

## Safe Recommendation

Recommend NSA split-RCA between LTE anchor and NR secondary-node behavior.

## Guardrail

Do not recommend NSA mobility or SN configuration changes without human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
