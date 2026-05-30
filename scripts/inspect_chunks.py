from __future__ import annotations

from pathlib import Path
from collections import Counter, defaultdict
import json
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
KB_DIR = ROOT / "knowledge_base"
ARTIFACTS_DIR = ROOT / "artifacts"

# Allow running from project root without installing package
sys.path.insert(0, str(ROOT))

from app.ingestion import load_markdown_documents, chunk_documents


def preview(text: str, max_chars: int = 260) -> str:
    text = " ".join(text.split())
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + "..."


def main() -> int:
    ARTIFACTS_DIR.mkdir(exist_ok=True)

    documents = load_markdown_documents(KB_DIR)
    chunks = chunk_documents(documents)

    if not documents:
        print("ERROR: no Markdown documents loaded.")
        return 1

    if not chunks:
        print("ERROR: no chunks created.")
        return 1

    print("RAG Chunk Inspection")
    print("====================")
    print(f"Knowledge base: {KB_DIR}")
    print(f"Documents loaded: {len(documents)}")
    print(f"Chunks created: {len(chunks)}")

    docs_by_type = Counter(doc.source_type for doc in documents)
    chunks_by_type = Counter(chunk.metadata.get("source_type", "unknown") for chunk in chunks)

    print("\nDocuments by type:")
    for key, value in sorted(docs_by_type.items()):
        print(f" - {key}: {value}")

    print("\nChunks by type:")
    for key, value in sorted(chunks_by_type.items()):
        print(f" - {key}: {value}")

    print("\nTop source files by chunk count:")
    by_file = Counter(chunk.metadata.get("source_file", "unknown") for chunk in chunks)
    for source_file, count in by_file.most_common(10):
        print(f" - {source_file}: {count}")

    print("\nSample chunks:")
    for chunk in chunks[:8]:
        print("\n---")
        print(f"chunk_id: {chunk.chunk_id}")
        print(f"source: {chunk.metadata.get('source_path')}")
        print(f"type: {chunk.metadata.get('source_type')}")
        print(f"heading: {chunk.metadata.get('heading')}")
        print(f"words: {chunk.metadata.get('word_count')}")
        print(f"preview: {preview(chunk.text)}")

    # Write JSONL for inspection and future embedding pipeline
    jsonl_path = ARTIFACTS_DIR / "chunks_preview.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as f:
        for chunk in chunks:
            row = {
                "chunk_id": chunk.chunk_id,
                "text": chunk.text,
                "metadata": chunk.metadata,
            }
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # Write CSV summary
    csv_path = ARTIFACTS_DIR / "chunks_summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "chunk_id",
                "source_file",
                "source_type",
                "domain",
                "scenario",
                "issue_type",
                "heading",
                "word_count",
                "char_count",
            ],
        )
        writer.writeheader()
        for chunk in chunks:
            m = chunk.metadata
            writer.writerow({
                "chunk_id": chunk.chunk_id,
                "source_file": m.get("source_file", ""),
                "source_type": m.get("source_type", ""),
                "domain": m.get("domain", ""),
                "scenario": m.get("scenario", ""),
                "issue_type": m.get("issue_type", ""),
                "heading": m.get("heading", ""),
                "word_count": m.get("word_count", ""),
                "char_count": m.get("char_count", ""),
            })

    print("\nArtifacts written:")
    print(f" - {jsonl_path.relative_to(ROOT)}")
    print(f" - {csv_path.relative_to(ROOT)}")

    print("\nStep 3 passed: documents can be loaded, chunked, and inspected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
