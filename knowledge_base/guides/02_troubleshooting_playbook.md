---
title: GNT Troubleshooting Playbook
domain: 5G NR RCA
document_type: playbook
intended_use: RAG retrieval for root cause analysis and recommendation planning
keywords:
  - troubleshooting
  - RCA
  - capacity
  - RF coverage
  - interference
  - accessibility
  - mobility
  - PUCCH
  - RACH
---

# GNT Troubleshooting Playbook

## Purpose

This playbook provides general RCA decision logic for the Global Network Twin rApp.

The agent should use this document when classifying a cell issue and deciding which specialized guide to retrieve next.

---

## General RCA sequence

The recommended diagnosis sequence is:

1. Check availability.
2. Check accessibility.
3. Check retainability/drop behavior when available.
4. Check mobility/handover.
5. Check user throughput.
6. Check load and PRB utilization.
7. Check RF quality using SINR, CQI, MCS, and BLER.
8. Check UL control/access indicators such as RACH, PUCCH, SR, and CSI.
9. Check whether the issue is isolated, cluster-wide, time-bound, or persistent.
10. Generate recommendation with evidence and confidence.
11. Apply policy guardrails before any action output.

---

## Do not diagnose from one KPI

A single degraded KPI should not be used as final diagnosis.

Examples:

- Low throughput alone does not prove capacity congestion.
- High PRB alone does not prove user experience is poor.
- Poor SINR alone does not prove interference; it may be weak coverage.
- High RACH failure alone does not prove PRACH misconfiguration.
- High HO failure alone does not prove missing neighbor.

The agent should combine at least three evidence points where possible.

---

## Capacity-bound diagnosis

A cell is likely capacity-bound when:

- DL PRB utilization is high.
- Active UE count is high.
- DL UE throughput is low.
- Traffic demand is high.
- SINR or CQI is acceptable.
- BLER is not the dominant cause.
- Degradation is strongest during busy hour.

Recommended classification:

`capacity_bound`

Recommended next guide:

`04_capacity_bound_guide.md`

---

## RF coverage or interference diagnosis

A cell is likely RF-quality limited when:

- SINR/CQI is poor.
- MCS is low.
- BLER is high.
- Throughput is low.
- PRB utilization may be low or moderate.
- Degradation may affect cell-edge users.
- UL PUSCH SINR or PUCCH SINR may also be poor.

Recommended classification:

`rf_quality_limited`

Recommended next guide:

`05_rf_coverage_interference_guide.md`

---

## Mobility or handover diagnosis

A cell is likely mobility-limited when:

- HO success rate is degraded.
- Failures are concentrated on specific source-target relations.
- Drops occur near coverage borders.
- Ping-pong, too-late HO, too-early HO, or missing-neighbor symptoms appear.
- Throughput may degrade due to unstable serving-cell selection.

Recommended classification:

`mobility_degradation`

Recommended next guide:

`06_mobility_handover_guide.md`

---

## RACH/accessibility diagnosis

A cell is likely access-limited when:

- RACH completion success rate is degraded.
- Accessibility is degraded.
- RRC setup or DRB setup success is degraded.
- Failures occur during initial access, handover access, or heavy busy-hour load.
- UL interference or PRACH resource collision may be present.

Recommended classification:

`accessibility_or_rach_degradation`

Recommended next guide:

`07_rach_accessibility_guide.md`

---

## PUCCH / UL control diagnosis

A cell is likely UL-control limited when:

- PUCCH utilization is high.
- PUCCH SINR is poor or unstable.
- Scheduling requests are excessive or failing.
- CSI reporting load is high.
- Accessibility or UL throughput degrades without clear DL RF cause.
- Active UE count is high.

Recommended classification:

`ul_control_congestion`

Recommended next guide:

`08_pucch_ul_control_guide.md`

---

## Mixed-issue diagnosis

Many real cells have mixed issues.

Example:

High DL PRB + poor SINR + low throughput means the cell may be both capacity constrained and RF-quality constrained.

The agent should:
- identify primary issue
- identify secondary issue
- explain why primary issue was selected
- avoid overconfident action
- require human review when mixed evidence exists

Recommended classification:

`mixed_degradation`

---

## Confidence scoring guidance

High confidence:
- at least three KPIs support the same diagnosis
- trend is consistent
- no major contradictory indicators

Medium confidence:
- two or three KPIs support diagnosis
- some missing or contradictory data

Low confidence:
- insufficient data
- only one KPI available
- conflicting indicators
- synthetic assumptions dominate

---

## Recommendation style

Recommendations should be:

- evidence-based
- bounded by confidence level
- separated into immediate checks and planning actions
- safe for mock policy generation
- clear about human review requirement

Bad recommendation:

`Change RF parameters to fix the issue.`

Better recommendation:

`The cell appears capacity-bound because DL PRB utilization and active UE count are high while SINR is acceptable and throughput is degraded. Recommend capacity planning review for carrier addition, refarming, load balancing, or sector split. Human approval is required before any policy action.`

---

## Human approval rule

Any recommendation that could affect live RAN configuration requires human approval.

Examples:
- neighbor changes
- handover parameter changes
- power changes
- tilt recommendations
- PUCCH/SR/CSI configuration changes
- load-balancing policies
- capacity expansion plans
- A1 policy publication
