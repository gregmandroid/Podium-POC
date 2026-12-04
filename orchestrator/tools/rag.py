"""RAG tool — ChromaDB + local embeddings over data/docs/.

v1: simple file search fallback so RAG works even before ChromaDB is built.
v2: build the Chroma collection from data/docs/*.md with EMBED_MODEL.
"""
import os

DOCS_DIR = "data/docs"


def search(query: str, k: int = 3) -> str:
    hits = []
    if not os.path.isdir(DOCS_DIR):
        return ""
    q = query.lower()
    for root, _, files in os.walk(DOCS_DIR):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            try:
                text = open(path, encoding="utf-8").read()
            except Exception:
                continue
            # Simple keyword fallback — replace with Chroma similarity in Phase 3.
            if any(w in text.lower() for w in q.split() if len(w) > 3):
                hits.append(f"--- {path} ---\n{text[:1500]}")
            if len(hits) >= k:
                break
    return "\n\n".join(hits)
