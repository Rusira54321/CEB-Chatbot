"""Shared model/vector-store lifecycle for the API process."""

import logging
import time
from contextlib import asynccontextmanager
from threading import Lock

from starlette.concurrency import run_in_threadpool

from backend.Embedding import EmbeddingService
from backend.config import settings
from backend.errors import PipelineError
from backend.observability import event_log
from backend.vector_store import ChromaVectorStore


class Runtime:
    def __init__(self) -> None:
        self.embedding: EmbeddingService | None = None
        self.store: ChromaVectorStore | None = None
        self.embedding_lock = Lock()
        self.startup_error: str | None = None
        self.record_count = 0


runtime = Runtime()


def initialize_runtime() -> None:
    runtime.embedding = EmbeddingService(
        model_name=settings.embedding_model_name,
        use_fp16=settings.embedding_use_fp16,
    )
    runtime.store = ChromaVectorStore(
        persist_directory=str(settings.chroma_path),
        collection_name=settings.chroma_collection,
    )
    runtime.record_count = runtime.store.count()
    if runtime.record_count == 0:
        raise RuntimeError("configured ChromaDB collection is empty")


@asynccontextmanager
async def lifespan(_):
    started = time.perf_counter()
    try:
        await run_in_threadpool(initialize_runtime)
        runtime.startup_error = None
        event_log(
            logging.INFO,
            "runtime_ready",
            collection=settings.chroma_collection,
            documents=runtime.record_count,
            embedding_model=settings.embedding_model_name,
        )
    except Exception as exc:
        runtime.startup_error = type(exc).__name__
        event_log(
            logging.ERROR,
            "runtime_initialization_failed",
            error_type=type(exc).__name__,
            elapsed_ms=round((time.perf_counter() - started) * 1000),
        )
    yield


def get_runtime() -> tuple[EmbeddingService, ChromaVectorStore]:
    if runtime.startup_error or runtime.embedding is None or runtime.store is None:
        raise PipelineError(
            "backend_not_ready",
            "The chatbot service is not ready. Check the backend configuration and logs.",
            503,
        )
    return runtime.embedding, runtime.store
