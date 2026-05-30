---
title: Mobility and Handover Guide
domain: 5G NR Mobility Optimization
document_type: scenario_guide
intended_use: RAG retrieval for handover and mobility RCA
keywords:
  - handover
  - mobility
  - HO success
  - neighbor
  - too late handover
  - too early handover
  - ping pong
  - NSA
  - SA
---

# Mobility and Handover Guide

## Definition

Mobility degradation occurs when users fail to move reliably between serving cells, beams, carriers, or RATs.

Symptoms may include:
- HO success degradation
- drops during mobility
- unstable serving-cell behavior
- ping-pong
- poor throughput near borders
- NSA secondary node addition/reconfiguration problems

---

## Primary evidence

Strong evidence for mobility degradation:

- HO success rate is degraded
- failures concentrated on specific neighbor relation
- drops increase around mobility events
- RACH failures occur during HO access
- serving cell changes are unstable
- throughput degrades near cell border
- NSA SN addition or reconfiguration fails

---

## Common root causes

### Missing neighbor

Likely when:
- users move from one coverage area to another but target relation is absent
- failures cluster near a specific border
- drive-test/MDT shows strong target but no HO attempt

Action:
- review neighbor relation and ANR behavior
- validate target cell availability and configuration

### Too-late handover

Likely when:
- serving signal degrades before HO completes
- failures occur at weak serving coverage
- drops happen before target becomes serving

Action:
- review A3/A5 thresholds, offsets, TTT, hysteresis
- check coverage overlap
- check target accessibility

### Too-early handover

Likely when:
- UE moves to target too early and target quality is not stable
- failures or returns occur shortly after HO

Action:
- review offsets, hysteresis, TTT
- validate target dominance and overlap

### Ping-pong

Likely when:
- UE repeatedly moves between two cells
- HO attempts are frequent
- throughput and signaling stability degrade

Action:
- review hysteresis and TTT
- review cell overlap
- review load-balancing settings
- validate antenna footprint

### Target cell issue

Likely when:
- HO attempts to one target fail from multiple source cells
- target has poor availability, accessibility, or RACH completion

Action:
- investigate target cell health
- do not tune only source-side parameters

---

## NSA-specific mobility issues

In NSA, mobility can involve LTE anchor and NR secondary node behavior.

Common symptoms:
- SN addition failure
- SN reconfiguration failure
- PSCell change failure
- NR leg release due to coverage or configuration issue

Recommended checks:
- LTE anchor health
- NR target cell availability
- X2/Xn/F1-related conditions where available
- NR coverage overlap
- SN addition/reconfiguration success metrics

---

## RACH relationship

HO failure may be caused by RACH/access issue on the target cell. The agent should retrieve RACH guidance when:

- HO failures align with RACH completion degradation
- target-cell access performance is poor
- beam/access symptoms exist
- failures occur at handover execution stage

---

## Capacity relationship

Mobility failures may increase during high load due to:

- admission control
- target congestion
- scheduler delay
- overloaded anchor or target
- control-channel resource pressure

The agent should check PRB and active UE count before tuning mobility parameters.

---

## Recommended GNT output

The agent should include:

- affected source cell
- affected target cell if known
- dominant failure pattern
- relation-specific vs cell-wide issue
- mobility root cause hypothesis
- recommended validation steps
- human approval flag for parameter changes

---

## Human approval

Human approval is required before recommending:

- neighbor additions/deletions
- A3/A5 threshold changes
- offset changes
- TTT/hysteresis changes
- load-balancing changes
- NSA anchor/secondary-node parameter changes
