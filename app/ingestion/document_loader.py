from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any
import re


@dataclass
class MarkdownDocument:
    """A loaded Markdown knowledge-base document."""
    source_path: str
    source_file: str
    source_type: str
    metadata: dict[str, Any]
    body: str


def _parse_scalar(value: str) -> Any:
    """Parse a simple YAML-like scalar value without external dependencies."""
    value = value.strip()

    if value == "":
        return ""

    if value.lower() in {"true", "false"}:
        return value.lower() == "true"

    # Inline list: [a, b, c]
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [item.strip().strip("'\"") for item in inner.split(",")]

    # Remove wrapping quotes
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        return value[1:-1]

    return value


def parse_front_matter(text: str) -> tuple[dict[str, Any], str]:
    """
    Parse simple YAML-style front matter from a Markdown document.

    This parser intentionally avoids external dependencies for Step 3.
    It supports:
    - key: value
    - key:
        - item 1
        - item 2
    """
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text

    raw_meta = parts[1].strip("\n")
    body = parts[2].lstrip("\n")

    metadata: dict[str, Any] = {}
    current_list_key: str | None = None

    for raw_line in raw_meta.splitlines():
        line = raw_line.rstrip()

        if not line.strip():
            continue

        # List item under current key
        if current_list_key and line.strip().startswith("- "):
            metadata.setdefault(current_list_key, []).append(line.strip()[2:].strip())
            continue

        # New key
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()

            if value == "":
                metadata[key] = []
                current_list_key = key
            else:
                metadata[key] = _parse_scalar(value)
                current_list_key = None

    return metadata, body


def infer_source_type(path: Path) -> str:
    """Infer source type from knowledge_base subfolder."""
    parts = set(path.parts)
    if "guides" in parts:
        return "guide"
    if "cases" in parts:
        return "case"
    if "public_refs" in parts:
        return "public_ref"
    return "unknown"


def load_markdown_documents(kb_dir: str | Path) -> list[MarkdownDocument]:
    """
    Load all Markdown files from the knowledge base.

    Skips README files by default because they are project instructions,
    not engineering knowledge.
    """
    kb_dir = Path(kb_dir)
    documents: list[MarkdownDocument] = []

    for path in sorted(kb_dir.rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue

        text = path.read_text(encoding="utf-8")
        metadata, body = parse_front_matter(text)

        metadata.setdefault("title", path.stem)
        metadata["source_file"] = path.name
        metadata["source_path"] = str(path.relative_to(kb_dir))
        metadata["source_type"] = infer_source_type(path)

        documents.append(
            MarkdownDocument(
                source_path=str(path.relative_to(kb_dir)),
                source_file=path.name,
                source_type=infer_source_type(path),
                metadata=metadata,
                body=body,
            )
        )

    return documents
