# Docker Guide

## What Step 9 adds

This project now includes:

```text
Dockerfile
Dockerfile.dashboard
docker-compose.yml
.dockerignore
render.yaml
scripts/check_docker_readiness.py
```

## API container

Build:

```bash
docker build -t telecom-rag-copilot-api .
```

Run:

```bash
docker run --rm -p 8000:8000 telecom-rag-copilot-api
```

Open:

```text
http://localhost:8000/docs
```

Health check:

```bash
curl http://localhost:8000/health
```

PowerShell:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/health"
```

## Dashboard container

Build:

```bash
docker build -f Dockerfile.dashboard -t telecom-rag-copilot-dashboard .
```

Run:

```bash
docker run --rm -p 8501:8501 telecom-rag-copilot-dashboard
```

Open:

```text
http://localhost:8501
```

## Docker Compose

Run API and dashboard together:

```bash
docker compose up --build
```

Open:

```text
API:       http://localhost:8000/docs
Dashboard: http://localhost:8501
```

Stop:

```bash
docker compose down
```

## Readiness check

Before building Docker images, run:

```bash
python scripts/check_docker_readiness.py
```

Expected result:

```text
Docker readiness check passed.
```

## Why this matters for the portfolio

You can now say:

> I containerized the 5G RAN Knowledge Copilot with Docker, exposing a FastAPI service and Streamlit dashboard with reproducible local startup via Docker Compose.
