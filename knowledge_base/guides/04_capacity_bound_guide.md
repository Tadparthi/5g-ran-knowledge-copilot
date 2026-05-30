---
title: Capacity-Bound Cell Guide
domain: 5G NR Capacity Optimization
document_type: scenario_guide
intended_use: RAG retrieval for capacity-bound diagnosis and planning recommendations
keywords:
  - capacity bound
  - high PRB
  - low throughput
  - active users
  - carrier addition
  - refarming
  - sector split
  - load balancing
---

# Capacity-Bound Cell Guide

## Definition

A capacity-bound cell is a cell where traffic demand exceeds available radio resources during one or more periods, usually busy hour.

The most common symptom is:

High PRB utilization + high active UE count + degraded throughput + acceptable RF quality

---

## Primary evidence

Strong evidence for capacity-bound degradation:

- DL PRB utilization is high.
- Active UE count is high.
- DL UE throughput is low.
- Traffic volume is high.
- SINR/CQI is acceptable.
- BLER is not the dominant problem.
- Degradation is strongest during busy hour.
- Peer cells with lower load perform better.

---

## Supporting evidence

Additional supporting evidence:

- high scheduler utilization
- low spectral efficiency due to many cell-edge users
- high number of connected users
- high QoS demand
- low per-user resource availability
- high buffering or latency where available
- repeat busy-hour pattern across multiple days

---

## Counter-evidence

Do not classify as purely capacity-bound if:

- SINR is very poor
- CQI/MCS are very low
- BLER is high and dominant
- PRB utilization is low
- traffic demand is low
- issue occurs all day regardless of load
- cell availability is degraded

In these cases, retrieve RF, availability, or mixed-issue guidance.

---

## Recommended immediate checks

The agent should recommend checking:

1. Busy-hour trend.
2. DL and UL PRB utilization.
3. Active UE count.
4. DL/UL traffic volume.
5. DL/UL throughput.
6. SINR/CQI/MCS.
7. BLER.
8. Neighbor-cell load.
9. Band/layer distribution.
10. Any event, outage, or abnormal traffic condition.

---

## Recommended planning actions

Possible capacity-relief actions:

- carrier addition
- spectrum refarming
- sector split
- small cell addition
- load balancing
- traffic steering
- NR layer optimization
- LTE/NR anchoring review in NSA
- QoS/scheduler review
- capacity expansion business case

---

## What not to recommend first

Do not recommend RF tilt or power change as the first action if:

- SINR is acceptable
- BLER is controlled
- high PRB and high active users explain the degradation

RF changes may still be considered later, but not as the primary capacity solution.

---

## Example GNT diagnosis

Input:

```json
{
  "affected_cell": "cell_A",
  "dl_prb_utilization": 92,
  "active_ue_count": 244,
  "dl_average_ue_throughput_mbps": 1.8,
  "mean_sinr_db": 5.7,
  "dl_bler": 8
}
```

Diagnosis:

`capacity_bound`

Reasoning:

The cell has high resource utilization and high active UE load while SINR remains acceptable. Throughput collapse is likely driven by resource contention rather than primary RF quality failure.

Recommended action:

Evaluate carrier addition, refarming, sector split, or load balancing. Policy action requires human approval.

---

## A1 policy guidance

For capacity-bound issues, GNT may produce mock A1 guidance such as:

- recommend load balancing review
- recommend capacity expansion review
- recommend traffic steering candidate evaluation
- recommend policy approval workflow

The GNT rApp should not directly execute capacity changes.

---

## Human approval

Always require human approval for:

- load balancing policy
- traffic steering policy
- refarming recommendation
- carrier addition
- sector split
- scheduler/QoS changes
