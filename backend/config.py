"""Application settings and environment loading."""

import os
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import load_dotenv


BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent

# Support backend/.env and the project-root .env. The backend file takes precedence.
load_dotenv(BACKEND_DIR / ".env", override=False)
load_dotenv(PROJECT_ROOT / ".env", override=False)


def _integer(name: str, default: int, minimum: int = 1) -> int:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise RuntimeError(f"{name} must be an integer") from exc
    if value < minimum:
        raise RuntimeError(f"{name} must be at least {minimum}")
    return value


def _chroma_path() -> Path:
    configured = Path(os.getenv("CHROMA_DB_PATH", "chroma_db"))
    if not configured.is_absolute():
        configured = BACKEND_DIR / configured
    return configured.resolve()


def _cors_origins() -> tuple[str, ...]:
    raw = os.getenv(
        "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
    )
    origins = tuple(origin.strip() for origin in raw.split(",") if origin.strip())
    if "*" in origins:
        raise RuntimeError("CORS_ORIGINS must list explicit origins, not '*'")
    for origin in origins:
        parsed = urlsplit(origin)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise RuntimeError("CORS_ORIGINS must contain valid HTTP or HTTPS origins")
    return origins


@dataclass(frozen=True)
class Settings:
    gemini_api_key: str
    gemini_model: str
    gemini_input_context_window: int
    gemini_max_output_tokens: int
    gemini_timeout_seconds: int
    chroma_path: Path
    chroma_collection: str
    embedding_model_name: str
    embedding_use_fp16: bool
    embedding_max_length: int
    retrieval_k: int
    max_history_messages: int
    cors_origins: tuple[str, ...]
    log_level: str


def load_settings() -> Settings:
    model = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen").strip()
    if not re.fullmatch(r"[A-Za-z0-9._:-]{1,120}", model):
        raise RuntimeError("GEMINI_MODEL contains unsupported characters")

    return Settings(
        gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip(),
        gemini_model=model,
        gemini_input_context_window=_integer("GEMINI_INPUT_CONTEXT_WINDOW", 1_000_000),
        gemini_max_output_tokens=_integer("GEMINI_MAX_OUTPUT_TOKENS", 2048),
        gemini_timeout_seconds=_integer("GEMINI_TIMEOUT_SECONDS", 90),
        chroma_path=_chroma_path(),
        chroma_collection=os.getenv("CHROMA_COLLECTION", "ceb_knowledge_base").strip(),
        embedding_model_name=os.getenv("EMBEDDING_MODEL_NAME", "BAAI/bge-m3").strip(),
        embedding_use_fp16=os.getenv("EMBEDDING_USE_FP16", "true").strip().lower()
        in {"1", "true", "yes", "on"},
        embedding_max_length=_integer("EMBEDDING_MAX_LENGTH", 8192),
        retrieval_k=_integer("RETRIEVAL_K", 3),
        max_history_messages=_integer("MAX_HISTORY_MESSAGES", 20),
        cors_origins=_cors_origins(),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )


settings = load_settings()
