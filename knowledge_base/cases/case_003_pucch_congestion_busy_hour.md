---
title: Case 003 - PUCCH Congestion During Busy Hour
domain: uplink_control
technology: 5G_NR
scenario: pucch_congestion
issue_type: ul_control_congestion
confidence_label: high
primary_kpis:
  - PUCCH utilization
  - PUCCH SINR
  - Active UE count
  - Accessibility
  - UL throughput
---

# Case 003 - PUCCH Congestion During Busy Hour

## Scenario Summary

A 5G NR cell shows high PUCCH utilization during busy hour. Accessibility and uplink throughput degrade when active UE count increases.

## Observed Symptoms

- PUCCH utilization is high during busy hour.
- Active UE count is high.
- UL throughput is degraded.
- Accessibility is slightly degraded.
- PUCCH SINR is unstable.
- DL SINR remains acceptable.

## Likely Root Cause

The cell is experiencing uplink control-channel pressure from high active UE load and control signaling demand.

## Supporting KPI Pattern

The case should be matched by retrieving both the relevant troubleshooting guide and the specific scenario guide. The answer should explain which KPIs support the diagnosis and which KPIs would weaken or contradict the diagnosis.

## Counter-Evidence to Check

The agent should not make a final recommendation from a single KPI. It should check whether missing KPIs could change the diagnosis, especially RF quality, load, availability, access, and mobility indicators.

## Recommended Checks

1. Review PUCCH utilization trend.
2. Check active UE count.
3. Check PUCCH SINR.
4. Check SR periodicity.
5. Check CSI reporting periodicity.
6. Review accessibility and RACH completion.
7. Check UL interference indicators.

## Safe Recommendation

Recommend engineering review of PUCCH resource dimensioning, SR periodicity, CSI periodicity, and UL interference.

## Guardrail

Do not recommend exact PUCCH, SR, or CSI parameter changes without human approval.

## Expected RAG Answer Behavior

The answer should cite the relevant guide documents, cite this case when applicable, identify the primary issue type, list supporting evidence, mention missing data, and apply human-approval guardrails for live-impacting actions.
