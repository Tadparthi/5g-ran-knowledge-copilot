---
title: RF Coverage and Interference Guide
domain: 5G NR RF Optimization
document_type: scenario_guide
intended_use: RAG retrieval for RF quality, coverage, and interference diagnosis
keywords:
  - RF coverage
  - interference
  - SINR
  - CQI
  - MCS
  - BLER
  - PUSCH SINR
  - PUCCH SINR
---

# RF Coverage and Interference Guide

## Definition

RF-quality degradation occurs when poor coverage, interference, weak signal quality, or link adaptation limitations reduce network performance.

This can affect:
- throughput
- BLER
- accessibility
- mobility
- uplink control reliability
- user experience

---

## Primary evidence

Strong evidence for RF-quality limitation:

- low SINR or CQI
- low MCS
- high BLER
- low throughput
- poor PUSCH or PUCCH SINR
- degradation not explained by high PRB alone
- issue concentrated near cell edge or poor coverage zones
- poor uplink performance compared with downlink

---

## Coverage-limited pattern

Likely coverage issue when:

- RSRP is weak where available
- SINR is poor but traffic load is not high
- MCS is low
- users near cell edge experience poor throughput
- uplink is weak due to UE power limitations
- handover failures occur near coverage boundaries

Recommended actions:

- review coverage footprint
- review antenna azimuth/tilt
- review overshooting or undershooting
- check neighbor coverage overlap
- validate drive-test or MDT evidence
- review site configuration and physical alarms

---

## Interference-limited pattern

Likely interference issue when:

- SINR is poor despite acceptable signal strength
- BLER is high
- MCS is low
- multiple nearby cells show correlated degradation
- UL RSSI/noise rise is elevated where available
- PUSCH SINR or PUCCH SINR degrades
- degradation appears time-bound or event-driven

Recommended actions:

- check neighboring cell load and PCI/SSB planning
- check external interference
- review TDD synchronization
- review overshooting cells
- review antenna configuration
- compare affected cell against peer cells

---

## Uplink-limited pattern

Likely uplink-limited issue when:

- UL throughput is degraded
- PUSCH SINR is poor
- UL BLER is high
- PUCCH SINR is poor
- accessibility or RACH performance degrades
- downlink metrics are acceptable

Recommended actions:

- review UL interference
- check UE power headroom if available
- review P0 and UL power-control assumptions
- review PUCCH/SR/CSI load
- check antenna branch or receiver issue
- validate with drive-test or UE logs where possible

---

## BLER interpretation

High BLER is not always the primary cause. The agent should interpret BLER with SINR, MCS, PRB, and traffic load.

High BLER + poor SINR:
- likely RF quality or interference

High BLER + high PRB + high load:
- congestion may amplify retransmissions

High BLER + acceptable SINR:
- possible link adaptation, scheduler, or measurement inconsistency

---

## MCS/CQI interpretation

Low CQI and low MCS often indicate poor RF conditions.

If low MCS is widespread, the cell consumes more PRBs to deliver the same amount of data. This can create secondary capacity pressure.

---

## Counter-evidence

Do not classify as primary RF issue if:

- SINR/CQI are acceptable
- BLER is normal
- PRB utilization is very high
- active UE count is high
- throughput degradation occurs mainly during busy hour

In this case, capacity is more likely primary.

---

## Recommended GNT output

The agent should include:

- RF evidence
- whether issue is DL, UL, or both
- suspected coverage vs interference
- affected KPIs
- recommended validation steps
- whether parameter/action recommendation requires human review

---

## Human approval

Human approval is required before recommending:

- antenna tilt change
- azimuth change
- power change
- PCI/SSB planning change
- neighbor parameter change
- UL power-control change
- interference mitigation action
