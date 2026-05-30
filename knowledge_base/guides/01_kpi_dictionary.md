---
title: GNT KPI Dictionary
domain: 5G NR RAN Optimization
document_type: reference
intended_use: RAG retrieval for KPI interpretation
keywords:
  - KPI dictionary
  - DL PRB
  - UL PRB
  - SINR
  - BLER
  - throughput
  - accessibility
  - handover
  - RACH
  - PUCCH
  - active users
---

# GNT KPI Dictionary

## Purpose

This document defines the key KPIs used by the Global Network Twin rApp and explains how they should be interpreted during automated RCA.

The agent should never interpret a KPI in isolation. KPI diagnosis should combine:
- load indicators
- RF quality indicators
- control-plane/access indicators
- mobility indicators
- throughput/user-experience indicators
- trend and delta behavior
- peer-cell or cluster comparison when available

---

## Cell Availability

### Meaning

Cell availability measures whether the cell is operational and available to carry traffic.

### Interpretation

Low availability usually indicates an operational or fault condition rather than a pure RF optimization issue.

Common causes:
- site outage
- carrier outage
- transport issue
- hardware fault
- planned maintenance
- software or configuration issue

### RCA guidance

If availability is low, the agent should prioritize operational alarm and outage analysis before recommending RF optimization.

### Recommended action category

- outage investigation
- alarm review
- transport/hardware escalation
- maintenance review

---

## Accessibility

### Meaning

Accessibility measures how successfully users can access the network and establish service.

Typical components may include:
- RRC setup success
- RACH completion
- DRB setup
- NSA secondary node addition
- SA/NSA weighted access success

### Interpretation

Accessibility degradation usually indicates that users are struggling to enter or establish service on the cell.

Common causes:
- RACH congestion or poor RACH coverage
- uplink interference
- PUCCH/PUCCH resource pressure
- admission control or capacity blocking
- configuration mismatch
- NSA SN addition/reconfiguration issue
- poor RF coverage
- overload during busy hour

### RCA guidance

Accessibility degradation should be separated into:
- RACH/access problem
- capacity/admission problem
- RF/uplink quality problem
- NSA/SA signaling problem
- configuration problem

---

## DL Average UE Throughput

### Meaning

Downlink average UE throughput reflects the average user-perceived downlink data rate.

### Interpretation

Low DL throughput can be caused by many conditions. The agent should compare it with PRB utilization, SINR/CQI, BLER, active UE count, traffic volume, and scheduler load.

### Common patterns

High DL PRB + low DL throughput + acceptable SINR:
- likely capacity-bound

Low DL PRB + low DL throughput + poor SINR:
- likely RF quality or coverage issue

High BLER + low throughput:
- likely link quality, interference, or retransmission issue

High active users + low per-user throughput:
- likely load sharing or capacity pressure

### Recommended supporting KPIs

- DL PRB utilization
- active UE count
- DL traffic volume
- SINR/CQI
- DL BLER
- modulation distribution
- MCS distribution
- spectral efficiency

---

## UL Average UE Throughput

### Meaning

Uplink average UE throughput reflects average user-perceived uplink data rate.

### Interpretation

Low UL throughput may be caused by uplink interference, weak UE transmit power margin, PUSCH quality degradation, UL PRB congestion, scheduler limitations, or poor coverage.

### Common patterns

High UL PRB + low UL throughput:
- likely UL capacity or scheduler congestion

Poor PUSCH SINR + high UL BLER:
- likely UL RF quality or interference

Good DL but poor UL:
- likely uplink-limited issue, power headroom limitation, or UL interference

### Recommended supporting KPIs

- UL PRB utilization
- PUSCH SINR
- UL BLER
- power headroom
- active UE count
- uplink traffic volume
- PUCCH utilization
- SR/CSI periodicity where available

---

## DL PRB Utilization

### Meaning

DL PRB utilization measures downlink physical resource block consumption.

### Interpretation

High DL PRB utilization indicates high scheduler resource usage. It is a strong capacity-pressure signal when combined with low throughput and high active UE count.

### Common patterns

High DL PRB + acceptable SINR + low throughput:
- capacity-bound

High DL PRB + high BLER:
- capacity pressure combined with link-quality degradation

Low DL PRB + low throughput:
- do not immediately classify as capacity-bound; check RF quality, traffic demand, and bottlenecks outside the cell

### Recommended actions

- evaluate carrier addition
- evaluate spectrum refarming
- evaluate sector split
- evaluate load balancing
- review scheduler/QoS configuration
- review high-traffic events

---

## UL PRB Utilization

### Meaning

UL PRB utilization measures uplink physical resource block consumption.

### Interpretation

High UL PRB utilization suggests uplink capacity pressure, heavy uplink demand, inefficient retransmissions, or increased control/data load.

### Common patterns

High UL PRB + poor PUSCH SINR:
- possible UL interference or coverage problem

High UL PRB + acceptable PUSCH SINR + low UL throughput:
- possible UL capacity pressure or scheduler limitation

High PUCCH utilization + UL access issues:
- possible UL control-channel congestion

---

## SINR

### Meaning

SINR measures signal quality relative to interference and noise.

### Interpretation

SINR is a link-quality indicator. In downlink, it is often inferred through CQI, MCS, BLER, or UE-reported measurements. In uplink, vendor counters may expose PUSCH or PUCCH SINR.

### Common patterns

Poor SINR + high BLER:
- link-quality issue

Poor SINR + low PRB:
- RF coverage/interference issue likely dominates

Acceptable SINR + high PRB + low throughput:
- capacity issue likely dominates

### RCA guidance

The agent should avoid recommending capacity expansion as the primary action when SINR is severely degraded and PRB utilization is not high.

---

## PUSCH SINR

### Meaning

PUSCH SINR measures uplink shared-channel quality.

### Interpretation

Poor PUSCH SINR can cause uplink throughput degradation, increased UL retransmissions, and access/session instability.

### Common causes

- uplink interference
- poor coverage
- UE power limitation
- antenna/feeder issue
- TDD interference
- external interferer
- overshooting neighbor cells causing uplink imbalance

---

## PUCCH SINR

### Meaning

PUCCH SINR measures uplink control-channel quality for HARQ ACK/NACK, SR, and CSI-related control signaling.

### Interpretation

Poor PUCCH SINR may lead to scheduling request issues, HARQ feedback problems, CSI reporting reliability problems, and general UL control-plane instability.

### RCA guidance

When PUCCH SINR is poor, check:
- PUCCH utilization
- SR periodicity
- CSI reporting periodicity
- UL interference
- coverage
- P0/UL power control settings
- UE distribution near cell edge

---

## BLER

### Meaning

Block Error Rate measures the percentage of transport blocks that fail initial decoding and require retransmission.

### Interpretation

Moderate BLER can be normal depending on link adaptation target. Persistently high BLER indicates link adaptation, interference, coverage, or scheduler stress.

### Common patterns

High BLER + poor SINR:
- RF quality or interference issue

High BLER + high PRB:
- congestion plus retransmission pressure

High initial UL BLER before DL degradation:
- UL interference or UL control/data reliability may be degrading before user-visible DL impact appears

### RCA guidance

The agent should separate:
- initial BLER
- residual BLER
- DL BLER
- UL BLER
- PDSCH/PUSCH specific BLER

---

## CQI

### Meaning

CQI is a UE-reported downlink channel-quality indicator used by the scheduler to select MCS.

### Interpretation

Low CQI usually indicates poor downlink radio quality, interference, weak signal, or cell-edge behavior.

### Relationship

SINR influences CQI. CQI influences MCS. MCS influences throughput and spectral efficiency.

Simplified chain:

SINR → CQI → MCS → throughput

### RCA guidance

If CQI and MCS are low while PRB utilization is not high, the issue is more likely RF quality than capacity.

---

## MCS

### Meaning

MCS determines modulation and coding used for transmission.

### Interpretation

Higher MCS usually means better spectral efficiency, assuming BLER is controlled. Low MCS indicates poor link quality or conservative scheduling.

### RCA guidance

MCS should be interpreted with SINR/CQI/BLER. Low MCS with high PRB can reduce cell capacity because more resources are needed to deliver the same payload.

---

## Active UE Count

### Meaning

Active UE count indicates the number of users being served or scheduled.

### Interpretation

High active UE count with high PRB and low throughput supports a capacity-bound diagnosis.

### RCA guidance

Active UE count should be interpreted with:
- PRB utilization
- traffic volume
- average throughput
- connected UE count
- scheduler utilization
- busy-hour trend

---

## Traffic Volume

### Meaning

Traffic volume measures carried data volume.

### Interpretation

High traffic volume with high PRB may indicate normal heavy demand. High traffic volume with low throughput may indicate user experience degradation due to capacity pressure.

### RCA guidance

The agent should compare traffic volume to:
- PRB utilization
- active UE count
- throughput
- historical baseline
- peer cells

---

## Handover Success Rate

### Meaning

HO success rate measures mobility procedure reliability.

### Interpretation

Low HO success can cause drops, poor user experience, and coverage-transition problems.

### Common causes

- missing neighbor
- wrong neighbor priority
- poor overlap
- too-late HO
- too-early HO
- ping-pong
- PCI/RSI confusion
- coverage hole
- parameter mismatch
- inter-RAT or NSA anchor issue

### RCA guidance

The agent should check whether degradation is isolated to specific source-target relations or broad across the cell.

---

## RACH Completion Success Rate

### Meaning

RACH completion success rate measures random access procedure completion reliability.

### Interpretation

RACH failures affect initial access, handover access, beam recovery, and uplink synchronization.

### Common causes

- weak coverage
- UL interference
- PRACH configuration issue
- root sequence collision or planning issue
- high access load
- preamble collision
- beam/SSB association issue
- timing advance or overshooting condition

---

## PUCCH Utilization

### Meaning

PUCCH utilization measures uplink control-channel resource usage.

### Interpretation

High PUCCH utilization may indicate pressure from SR, HARQ feedback, CSI reporting, many active UEs, or configuration inefficiency.

### Common causes

- dense active UE load
- aggressive SR periodicity
- aggressive CSI periodicity
- too few PUCCH resources
- beam/coverage instability causing repeated control signaling
- ghost preamble/access instability indirectly increasing control-channel load

### Recommended actions

- review PUCCH format allocation
- review SR periodicity
- review CSI reporting periodicity
- increase SR resources where appropriate
- review UL coverage and interference
- review control-channel dimensioning
