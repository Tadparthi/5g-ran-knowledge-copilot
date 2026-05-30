---
title: RACH and Accessibility Guide
domain: 5G NR Access Optimization
document_type: scenario_guide
intended_use: RAG retrieval for RACH completion, accessibility, and access setup RCA
keywords:
  - RACH
  - PRACH
  - accessibility
  - random access
  - access failure
  - RRC setup
  - DRB setup
  - preamble
  - SSB
---

# RACH and Accessibility Guide

## Definition

RACH and accessibility degradation occurs when UEs struggle to access the network or complete service setup.

This can affect:
- initial access
- handover access
- beam recovery
- uplink synchronization
- RRC setup
- DRB setup
- NSA secondary node addition

---

## Primary evidence

Strong evidence for access degradation:

- RACH completion success rate is low
- access failure rate is high
- accessibility KPI is degraded
- RRC setup success is degraded
- DRB setup success is degraded
- NSA SN addition or reconfiguration fails
- failures increase during busy hour
- UL quality or PUCCH performance is poor

---

## Common root causes

### Poor coverage

Likely when:
- access failures occur near cell edge
- uplink quality is poor
- PUSCH/PUCCH SINR is poor
- coverage footprint is weak

Action:
- review RF coverage
- check UL link budget
- validate with drive-test/MDT

### Uplink interference

Likely when:
- PUSCH or PUCCH SINR degrades
- UL BLER rises
- RACH failures increase
- failures appear time-bound or cluster-wide

Action:
- check UL interference/noise
- review neighbor behavior
- investigate external interference
- check TDD synchronization

### PRACH resource pressure or collision

Likely when:
- access attempts are high
- RACH completion drops during busy hour
- repeated preamble attempts occur
- high-density event or load exists

Action:
- review PRACH configuration
- review preamble format and resources
- review root sequence planning
- review access load

### Beam/SSB association issue

Likely when:
- access failures are beam-specific
- certain SSB beams underperform
- coverage is uneven across beams
- beam recovery symptoms exist

Action:
- review SSB beam footprint
- review beam planning
- compare beam-level counters if available

### Target-cell access issue during HO

Likely when:
- HO failures correlate with RACH failures
- target cell accessibility is degraded
- failures occur at HO execution/access stage

Action:
- diagnose target cell RACH/accessibility
- avoid tuning only source mobility parameters

---

## Accessibility decomposition

When accessibility is degraded, split the problem:

1. RACH failure
2. RRC setup failure
3. DRB setup failure
4. NSA SN addition failure
5. Admission/capacity blocking
6. RF/uplink quality issue
7. Configuration or transport issue

The agent should not use a generic “accessibility issue” label if a more specific sub-cause is available.

---

## Relationship with PUCCH

PUCCH congestion or poor PUCCH SINR can indirectly affect accessibility and session stability.

Retrieve PUCCH guide when:
- PUCCH utilization is high
- PUCCH SINR is poor
- SR failures or scheduling delays are suspected
- access issues occur under heavy active UE load

---

## Recommended GNT output

The agent should include:

- access failure type
- whether issue is RACH, RRC, DRB, NSA, or admission-related
- RF/UL supporting evidence
- load supporting evidence
- recommended next checks
- human approval requirement

---

## Human approval

Human approval is required before recommending:

- PRACH configuration changes
- root sequence changes
- RACH resource changes
- access barring/admission changes
- SSB/beam configuration changes
- power-control changes
