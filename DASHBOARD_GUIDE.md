# Dashboard Guide

## Start dashboard

```bash
python scripts/run_dashboard.py
```

Open:

```text
http://localhost:8501
```

## What to test

Try these questions:

```text
High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?
```

```text
Why is PUCCH utilization high during busy hour?
```

```text
Poor SINR, high BLER, low MCS, and low throughput. What should I check?
```

```text
Should I immediately publish an A1 policy if only DL throughput is low?
```

## What to show in a demo

1. Ask a telecom RCA question.
2. Show the grounded answer.
3. Show citations.
4. Open retrieved chunks.
5. Explain missing KPI suggestions.
6. Explain guardrails for live-impacting actions.

## Optional backend

The dashboard uses the local RAG service directly.

The FastAPI backend is still available separately:

```bash
python scripts/run_api.py
```

Open:

```text
http://127.0.0.1:8000/docs
```
