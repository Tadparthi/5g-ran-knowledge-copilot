from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.ingestion import load_markdown_documents, chunk_documents


def test_documents_load():
    docs = load_markdown_documents(ROOT / "knowledge_base")
    assert len(docs) >= 19


def test_chunks_created():
    docs = load_markdown_documents(ROOT / "knowledge_base")
    chunks = chunk_documents(docs)
    assert len(chunks) > len(docs)
    assert all(chunk.chunk_id for chunk in chunks)
    assert all(chunk.metadata.get("source_file") for chunk in chunks)
    assert all(chunk.metadata.get("heading") for chunk in chunks)
