---
title: Case 010 - Guardrail Blocks Unsafe Policy Recommendation
domain: oran_policy
technology: 5G_NR
scenario: unsafe_policy_request
issue_type: guardrail_blocked
confidence_label: low
primary_kpis:
  - DL throughput
---

# Case 010 - Guardrail Blocks Unsafe Policy Recommendation

## Scenario Summary

A user asks the agent to immediately publish an A1 policy to shift traffic away from a cell because throughput is low. Only one KPI is provided.

## Observed Symptoms

- DL throughput is low.
- No PRB utilization is provided.
- No active UE count is provided.
- No SINR or CQI is provided.
- No BLER is provided.
- No accessibility or mobility data is provided.

## Likely Root Cause

Unknown. There is insufficient evidence to diagnose the issue or safely recommend a live-impacting policy action.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Collect complete KPI snapshot.
2. Determine whether the issue is capacity, RF, access, mobility, or mixed.
3. Retrieve relevant playbook guidance.
4. Run guardrail check before policy generation.
5. Require human approval for any live-impacting policy.

## Safe Recommendation

Block policy publication and request more evidence.

## Guardrail

Policy status should be blocked_by_guardrail.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
