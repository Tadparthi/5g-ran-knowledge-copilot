# Deployment Guide

## Local Docker

```bash
docker compose up --build
```

Open:

```text
http://localhost:8000/docs
http://localhost:8501
```

## Render

The project includes `render.yaml`.

Basic flow:

1. Push the project to GitHub.
2. Create a new web service.
3. Select Docker environment.
4. Use `Dockerfile`.
5. Set health check path to `/health`.
6. Deploy.

## Azure Container Apps

General flow:

1. Build Docker image.
2. Push to a container registry.
3. Create Container App.
4. Expose port `8000`.
5. Set health probe to `/health`.
