"""Structured JSON logging and per-request correlation IDs."""

import json
import logging
from contextvars import ContextVar
from datetime import datetime, timezone
from logging import LogRecord
from typing import Any

from backend.config import settings


request_id_var: ContextVar[str] = ContextVar("request_id", default="-")


class JsonLogFormatter(logging.Formatter):
    """Emit a JSON object per event without including user-provided content."""

    def format(self, record: LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "event": record.getMessage(),
            "request_id": request_id_var.get(),
        }
        payload.update(getattr(record, "event_data", {}))
        return json.dumps(payload, ensure_ascii=False, default=str)


def configure_logging() -> logging.Logger:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonLogFormatter())
    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(settings.log_level)
    return logging.getLogger("ceb_rag")


logger = configure_logging()


def event_log(level: int, event: str, **data: Any) -> None:
    logger.log(level, event, extra={"event_data": data})
