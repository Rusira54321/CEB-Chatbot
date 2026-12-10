"""FastAPI routes and HTTP middleware for CEB Care."""

import logging
import sys
import time
import uuid
from pathlib import Path

# Support `uvicorn app:app` when the current directory is `backend/` by making
# the backend package importable as `backend.*`.
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.concurrency import run_in_threadpool

from backend.config import settings
from backend.errors import PipelineError
from backend.observability import event_log, request_id_var
from backend.rag_pipeline import run_pipeline
from backend.runtime import lifespan, runtime
from backend.schemas import ChatRequest


app = FastAPI(
    title="CEB Care RAG API",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-Request-ID"],
    expose_headers=["X-Request-ID"],
)


@app.middleware("http")
async def request_observability(request: Request, call_next):
    request_id = str(uuid.uuid4())
    token = request_id_var.set(request_id)
    started = time.perf_counter()
    status_code = 500

    try:
        response = await call_next(request)
        status_code = response.status_code
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-store"
        return response
    finally:
        event_log(
            logging.INFO if status_code < 500 else logging.ERROR,
            "http_request_completed",
            method=request.method,
            path=request.url.path,
            status_code=status_code,
            elapsed_ms=round((time.perf_counter() - started) * 1000),
        )
        request_id_var.reset(token)


@app.get("/health")
def health() -> dict[str, object]:
    ready = (
        runtime.startup_error is None
        and runtime.store is not None
        and runtime.embedding is not None
        and bool(settings.gemini_api_key)
    )
    return {
        "status": "ok" if ready else "degraded",
        "ready": ready,
        "collection": settings.chroma_collection,
        "documents": runtime.record_count if ready else 0,
        "model_configured": bool(settings.gemini_api_key),
        "model": settings.gemini_model,
    }


@app.post("/api/chat")
async def chat(body: ChatRequest) -> JSONResponse:
    try:
        result = await run_in_threadpool(run_pipeline, body)
        result["request_id"] = request_id_var.get()
        return JSONResponse(result)
    except PipelineError as exc:
        event_log(
            logging.WARNING,
            "pipeline_failed",
            error_code=exc.code,
            status_code=exc.status_code,
        )
        return JSONResponse(
            {
                "error": exc.public_message,
                "code": exc.code,
                "request_id": request_id_var.get(),
            },
            status_code=exc.status_code,
        )
    except Exception as exc:
        event_log(
            logging.ERROR,
            "pipeline_unexpected_error",
            error_type=type(exc).__name__,
        )
        return JSONResponse(
            {
                "error": "The chatbot encountered an unexpected error. Check the backend logs and try again.",
                "code": "internal_error",
                "request_id": request_id_var.get(),
            },
            status_code=500,
        )