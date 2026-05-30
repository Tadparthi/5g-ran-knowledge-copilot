# Interview Story

I built a 5G RAN Knowledge Copilot to demonstrate advanced RAG concepts in a telecom engineering use case.

The project uses a curated knowledge base containing KPI definitions, troubleshooting playbooks, O-RAN policy guardrails, and synthetic RCA cases. The system chunks the documents by Markdown headings, preserves metadata such as domain, scenario, and issue type, builds a retrieval index, and answers engineering questions with citations.

The answer does not come only from model memory. It is grounded in retrieved knowledge-base chunks. The response includes likely issue, confidence, supporting evidence, missing KPIs, source citations, and guardrail warnings when recommendations could affect live RAN configuration.

Best interview answer:

> This project demonstrates a production-style RAG workflow: knowledge-base design, chunking, metadata extraction, vector retrieval, grounded answer generation, citations, guardrails, evals, API exposure, dashboard UI, and Docker deployment. I applied it to 5G RAN troubleshooting because that is where my telecom expertise gives the AI system real domain value.
