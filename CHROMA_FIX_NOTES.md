# ChromaDB Fix Notes

## Fixed error

```text
AttributeError: 'LocalHashEmbeddingFunction' object has no attribute 'name'
```

## Cause

Newer ChromaDB versions expect custom embedding functions to implement additional methods such as `name`, `get_config`, and `build_from_config`.

## Fix

The project now avoids passing a custom embedding function to Chroma.

Instead:
- embeddings are calculated directly during `collection.add(...)`
- query embeddings are calculated directly during `collection.query(...)`

This is simpler and more stable for the project.

## Run

```bash
pip install -r requirements-optional-chroma.txt
python scripts/build_chroma_index.py
python scripts/test_chroma_retrieval.py
```
