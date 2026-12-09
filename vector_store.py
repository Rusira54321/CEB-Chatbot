"""Compatibility exports; the implementation lives in backend.vector_store."""

from backend.vector_store import BaseVectorStore, ChromaVectorStore

__all__ = ["BaseVectorStore", "ChromaVectorStore"]
