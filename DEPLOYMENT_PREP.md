# Deployment Prep

Step 9 prepares the app for deployment by adding Docker.

## Current deployable service

The FastAPI backend is the primary deployment target.

Important endpoint:

```text
GET /health
```

Render-compatible `render.yaml` is included, but Step 10 will handle deployment polish.

## Expected environment

No API keys are required for the current default local retrieval backend.

The container builds the local RAG index from the knowledge base during image build.
