# GitHub Push Guide

Recommended repo name:

```text
5g-ran-knowledge-copilot
```

Commands:

```bash
git init
git add .
git commit -m "Initial portfolio version of 5G RAN Knowledge Copilot"
git branch -M main
git remote add origin https://github.com/<your-username>/5g-ran-knowledge-copilot.git
git push -u origin main
```

Before pushing:

```bash
python scripts/final_smoke_test.py
docker compose up --build
```
