from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import hashlib
import re

from app.ingestion.document_loader import MarkdownDocument


@dataclass
class DocumentChunk:
    """A RAG-ready text chunk with metadata."""
    chunk_id: str
    text: str
    metadata: dict[str, Any]


HEADING_RE = re.compile(r"^(#{1,4})\s+(.+)$", flags=re.MULTILINE)


def _slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = value.strip("-")
    return value or "chunk"


def _short_hash(value: str) -> str:
    return hashlib.sha1(value.encode("utf-8")).hexdigest()[:8]


def split_markdown_by_headings(document: MarkdownDocument) -> list[DocumentChunk]:
    """
    Split a Markdown document into chunks by headings.

    Step 3 goal:
    - keep chunks inspectable
    - preserve source metadata
    - do not use embeddings yet
    """
    body = document.body.strip()
    matches = list(HEADING_RE.finditer(body))

    # If no headings, use whole body
    if not matches:
        chunk_text = body
        chunk_id = f"{_slugify(document.source_file)}-whole-{_short_hash(chunk_text)}"
        return [
            DocumentChunk(
                chunk_id=chunk_id,
                text=chunk_text,
                metadata={
                    **document.metadata,
                    "heading": document.metadata.get("title", document.source_file),
                    "heading_level": 0,
                    "chunk_index": 0,
                    "char_count": len(chunk_text),
                    "word_count": len(chunk_text.split()),
                },
            )
        ]

    chunks: list[DocumentChunk] = []

    for idx, match in enumerate(matches):
        heading_marks = match.group(1)
        heading = match.group(2).strip()
        start = match.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)

        section_text = body[start:end].strip()
        if not section_text:
            continue

        chunk_id_base = f"{document.source_path}-{idx}-{heading}"
        chunk_id = f"{_slugify(document.source_file)}-{idx:03d}-{_slugify(heading)}-{_short_hash(chunk_id_base)}"

        metadata = {
            **document.metadata,
            "heading": heading,
            "heading_level": len(heading_marks),
            "chunk_index": idx,
            "char_count": len(section_text),
            "word_count": len(section_text.split()),
        }

        chunks.append(
            DocumentChunk(
                chunk_id=chunk_id,
                text=section_text,
                metadata=metadata,
            )
        )

    return chunks


def chunk_documents(documents: list[MarkdownDocument]) -> list[DocumentChunk]:
    """Chunk all loaded Markdown documents."""
    chunks: list[DocumentChunk] = []

    for document in documents:
        chunks.extend(split_markdown_by_headings(document))

    return chunks
