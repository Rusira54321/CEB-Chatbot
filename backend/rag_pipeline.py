"""Conversational retrieval and grounded answer generation."""

import logging
import json
import re
import time
from typing import Any
from urllib.parse import urlsplit

import bleach

from backend.Embedding import EmbeddingService
from backend.config import settings
from backend.errors import PipelineError
from backend.gemini_client import gemini_client
from backend.observability import event_log
from backend.prompts import (
    QUERY_REWRITE_INSTRUCTIONS,
    QUERY_SHORTEN_INSTRUCTIONS,
    RAG_SYSTEM_INSTRUCTIONS,
    make_rag_prompt,
    make_rewrite_prompt,
    make_shorten_prompt,
)
from backend.runtime import get_runtime, runtime
from backend.schemas import ChatMessage, ChatRequest
from backend.vector_store import ChromaVectorStore


def clean_history(history: list[ChatMessage]) -> list[dict[str, str]]:
    return [
        {"role": message.role, "content": message.content.strip()}
        for message in history[-settings.max_history_messages :]
        if message.content.strip()
    ]


def count_embedding_tokens(embedding: EmbeddingService, text: str) -> int:
    """Count with the tokenizer already loaded by the existing BGE-M3 model."""
    return len(embedding.model.tokenizer.encode(text, add_special_tokens=True))


def _metadata_value(metadata: dict[str, Any], *aliases: str) -> Any:
    """Find the first populated metadata value, ignoring key case and separators."""
    normalized = {
        re.sub(r"[^a-z0-9]", "", str(key).casefold()): value
        for key, value in metadata.items()
    }
    for alias in aliases:
        value = normalized.get(re.sub(r"[^a-z0-9]", "", alias.casefold()))
        if value is None:
            continue
        if isinstance(value, str):
            if value.strip():
                return value.strip()
        elif isinstance(value, (int, float, bool)):
            return value
    return None


def _is_safe_web_url(value: str) -> bool:
    """Reject unsafe URL forms; provenance is separately checked against input data."""
    try:
        parsed = urlsplit(value.strip())
        hostname = (parsed.hostname or "").casefold()
        port = parsed.port
    except ValueError:
        return False
    return (
        parsed.scheme.casefold() in {"http", "https"}
        and bool(hostname)
        and parsed.username is None
        and parsed.password is None
        and port in (None, 443)
    )


def _normalize_chunk_metadata(metadata: dict[str, Any]) -> dict[str, Any]:
    """Keep stored fields and add stable display/search fields across schema variants."""
    source = _metadata_value(
        metadata, "source", "source_url", "document_url", "url", "uri",
        "file_path"
    )
    document_title = _metadata_value(
        metadata, "title", "document_title", "document_name", "source_title", "name","filename", "file_name"
    )
    section = _metadata_value(metadata, "section", "heading", "chapter")
    topic = _metadata_value(metadata, "topic", "subject", "category")
    title = document_title or topic or section or "CEB reference"
    source_url = ""
    for alias in ("source_url", "document_url", "url", "uri", "source"):
        source_url_candidate = _metadata_value(metadata, alias)
        if isinstance(source_url_candidate, str) and _is_safe_web_url(
            source_url_candidate
        ):
            source_url = source_url_candidate.strip()
            break

    # PDF page indexes and printed page labels are different coordinate systems;
    # never use one as a fallback for the other.
    pdf_page_start = _metadata_value(metadata, "pdf_page_start")
    pdf_page_end = _metadata_value(metadata, "pdf_page_end")
    printed_page_start = _metadata_value(metadata, "printed_page_start")
    printed_page_end = _metadata_value(metadata, "printed_page_end")
    page_start = _metadata_value(metadata, "page_start", "page", "page_number")
    page_end = _metadata_value(metadata, "page_end")
    if page_end is None:
        page_end = page_start

    # Preserve the original keys and values; add normalized fields for downstream use.
    return {
        **metadata,
        "title": str(title),
        "source": str(source) if source is not None else "",
        "source_url": source_url,
        "section": str(section) if section is not None else "",
        "topic": str(topic) if topic is not None else "",
        "pdf_page_start": pdf_page_start,
        "pdf_page_end": pdf_page_end,
        "printed_page_start": printed_page_start,
        "printed_page_end": printed_page_end,
        "page_start": page_start,
        "page_end": page_end,
    }


def _count_and_check_llm_prompt(system_instruction: str, prompt: str, stage: str) -> int:
    """Count a complete Gemini prompt and block generation when it exceeds the limit."""
    count_started = time.perf_counter()
    input_tokens = gemini_client.count_input_tokens(system_instruction, prompt)
    elapsed_ms = round((time.perf_counter() - count_started) * 1000)
    event_log(
        logging.INFO,
        "prompt_tokens_counted",
        stage=stage,
        input_tokens=input_tokens,
        input_context_limit=settings.gemini_input_context_window,
        count_duration_ms=elapsed_ms,
    )
    if input_tokens > settings.gemini_input_context_window:
        event_log(
            logging.WARNING,
            "prompt_context_limit_exceeded",
            stage=stage,
            input_tokens=input_tokens,
            input_context_limit=settings.gemini_input_context_window,
        )
        raise PipelineError(
            "input_context_limit_exceeded",
            "This chat has exceeded the input token limit. Please start a new chat.",
            413,
        )
    return input_tokens


def extract_chunks(results: dict[str, Any]) -> list[dict[str, Any]]:
    documents = (results.get("documents") or [[]])[0]
    metadatas = (results.get("metadatas") or [[]])[0]
    chunks = []

    for index, document in enumerate(documents):
        if not document:
            continue
        raw_metadata = metadatas[index] if index < len(metadatas) else None
        chunks.append(
            {
                "metadata": raw_metadata if isinstance(raw_metadata, dict) else {},
                "text": str(document),
            }
        )
    return chunks


def _parse_grounded_answer(
    response_text: str,
    chunks: list[dict[str, Any]],
    history: list[dict[str, str]],
) -> tuple[str, list[dict[str, Any]]]:
    """Validate Gemini's answer/source structure and keep references tied to retrieved chunks."""
    try:
        try:
            payload = json.loads(response_text)
        except json.JSONDecodeError:
            # Accept JSON wrapped in a Markdown fence or short leading text,
            # while still requiring a valid JSON object for the response.
            object_start = response_text.find("{")
            if object_start < 0:
                raise
            payload, _ = json.JSONDecoder().raw_decode(response_text[object_start:])
    except json.JSONDecodeError as exc:
        event_log(
            logging.WARNING,
            "gemini_answer_json_parse_failed",
            reason=exc.msg,
            error_position=exc.pos,
            response_chars=len(response_text),
        )
        raise PipelineError(
            "gemini_invalid_structured_response",
            "The language model returned an invalid answer format. Please try again.",
            502,
        ) from exc

    validation_reason = None
    if not isinstance(payload, dict):
        validation_reason = "top_level_value_is_not_an_object"
    elif not isinstance(payload.get("answer"), str) or not payload["answer"].strip():
        validation_reason = "answer_is_missing_or_not_a_nonempty_string"
    elif not isinstance(payload.get("sources"), list):
        validation_reason = "sources_is_missing_or_not_a_list"

    if validation_reason:
        event_log(
            logging.WARNING,
            "gemini_answer_structure_invalid",
            reason=validation_reason,
            top_level_keys=list(payload.keys()) if isinstance(payload, dict) else [],
            response_chars=len(response_text),
        )
        raise PipelineError(
            "gemini_invalid_structured_response",
            "The language model returned an invalid answer format. Please try again.",
            502,
        )

    selected_sources = []
    used_ids = set()
    for reference in payload["sources"]:
        if not isinstance(reference, dict):
            continue
        source_index = reference.get("index")
        if (
            not isinstance(source_index, int)
            or isinstance(source_index, bool)
            or source_index < 1
            or source_index > len(chunks)
        ):
            continue
        chunk = chunks[source_index - 1]
        chunk_id = f"S{source_index}"
        reference_html = reference.get("reference_html")
        if (
            chunk_id in used_ids
            or not isinstance(reference_html, str)
        ):
            continue
        used_ids.add(chunk_id)
        metadata = _normalize_chunk_metadata(chunk["metadata"])

        def allowed_reference_attribute(tag: str, name: str, value: str) -> bool:
            if tag != "a":
                return False
            if name == "href":
                return bool(metadata["source_url"]) and value == metadata["source_url"]
            if name == "target":
                return value == "_blank"
            if name == "rel":
                return value == "noopener noreferrer"
            return False

        safe_reference_html = bleach.clean(
            reference_html,
            tags={"p", "a", "strong", "em", "br"},
            attributes=allowed_reference_attribute,
            protocols={"http", "https"},
            strip=True,
        )
        selected_sources.append(
            {
                "id": chunk_id,
                "title": metadata["title"],
                "reference_html": safe_reference_html,
            }
        )

    allowed_answer_urls = set()

    def add_urls_from_text(value: str) -> None:
        for candidate in re.findall(
            r"https://[^\s<>\"']+", value, flags=re.IGNORECASE
        ):
            candidate = candidate.rstrip(".,;:!?)]}")
            if _is_safe_web_url(candidate):
                allowed_answer_urls.add(candidate)

    for message in history:
        add_urls_from_text(message.get("content") or "")
    for chunk in chunks:
        metadata = _normalize_chunk_metadata(chunk.get("metadata") or {})
        if metadata["source_url"]:
            allowed_answer_urls.add(metadata["source_url"])
        add_urls_from_text(chunk.get("text") or "")
        add_urls_from_text(json.dumps(chunk.get("metadata") or {}, ensure_ascii=False))

    def allowed_answer_attribute(tag: str, name: str, value: str) -> bool:
        if tag != "a":
            return False
        if name == "href":
            return value in allowed_answer_urls and _is_safe_web_url(value)
        if name == "target":
            return value == "_blank"
        if name == "rel":
            return value == "noopener noreferrer"
        return False

    safe_answer_html = bleach.clean(
        payload["answer"].strip(),
        tags={"p", "ul", "ol", "li", "a", "strong", "em", "br"},
        attributes=allowed_answer_attribute,
        protocols={"http", "https"},
        strip=True,
    )
    return safe_answer_html, selected_sources


def _rewrite_query(
    embedding: EmbeddingService,
    history: list[dict[str, str]],
    question: str,
) -> str:
    started = time.perf_counter()
    draft = make_rewrite_prompt(history, question)
    _count_and_check_llm_prompt(QUERY_REWRITE_INSTRUCTIONS, draft, "query_rewrite")
    rewritten_query, model_version, _ = gemini_client.generate_text(
        QUERY_REWRITE_INSTRUCTIONS, draft, stage="query_rewrite", max_output_tokens=256
    )
    rewritten_query = rewritten_query.strip().strip('"\'`')
    token_count = count_embedding_tokens(embedding, rewritten_query)
    shortened = False

    if token_count > settings.embedding_max_length:
        shortened = True
        shorten_prompt = make_shorten_prompt(history, question, rewritten_query)
        _count_and_check_llm_prompt(
            QUERY_SHORTEN_INSTRUCTIONS, shorten_prompt, "query_shorten"
        )
        rewritten_query, model_version, _ = gemini_client.generate_text(
            QUERY_SHORTEN_INSTRUCTIONS,
            shorten_prompt,
            stage="query_shorten",
            max_output_tokens=128,
        )
        rewritten_query = rewritten_query.strip().strip('"\'`')
        token_count = count_embedding_tokens(embedding, rewritten_query)

    elapsed_ms = round((time.perf_counter() - started) * 1000)
    if token_count > settings.embedding_max_length:
        event_log(
            logging.WARNING,
            "query_rewrite_exceeds_embedding_limit",
            query_tokens=token_count,
            max_length=settings.embedding_max_length,
        )
        raise PipelineError(
            "rewritten_query_too_long",
            "I couldn't produce a short enough search query. Please rephrase your question.",
            422,
        )

    event_log(
        logging.INFO,
        "query_rewritten",
        query_tokens=token_count,
        embedding_max_length=settings.embedding_max_length,
        model_version=model_version,
        elapsed_ms=elapsed_ms,
        shortened=shortened,
    )
    return rewritten_query


def run_pipeline(body: ChatRequest) -> dict[str, Any]:
    request_started = time.perf_counter()
    embedding, store = get_runtime()
    question = body.question.strip()
    if not question:
        raise PipelineError("empty_question", "Enter a question to continue.", 422)
    history = clean_history(body.history)

    rewritten_query = _rewrite_query(embedding, history, question)

    retrieval_started = time.perf_counter()
    with runtime.embedding_lock:
        query_vector = embedding.encode(
            text=rewritten_query,
            max_length=settings.embedding_max_length,
        )
    results = store.query(query_embedding=query_vector, n_results=settings.retrieval_k)
    chunks = extract_chunks(results)
    retrieval_distances = (results.get("distances") or [[]])[0]
    event_log(
        logging.INFO,
        "retrieval_completed",
        requested_k=settings.retrieval_k,
        retrieved_count=len(chunks),
        distances=retrieval_distances,
        elapsed_ms=round((time.perf_counter() - retrieval_started) * 1000),
    )

    prompt = make_rag_prompt(history, question, chunks)
    input_tokens = _count_and_check_llm_prompt(
        RAG_SYSTEM_INSTRUCTIONS, prompt, "final_answer"
    )

    generation_started = time.perf_counter()
    structured_response, model_version, generation_usage = gemini_client.generate_text(
        RAG_SYSTEM_INSTRUCTIONS,
        prompt,
        stage="final_answer",
        max_output_tokens=settings.gemini_max_output_tokens,
    )
    answer, sources = _parse_grounded_answer(structured_response, chunks, history)
    event_log(
        logging.INFO,
        "answer_generated",
        input_tokens=input_tokens,
        generated_output_tokens=generation_usage["output_tokens"],
        retrieved_count=len(chunks),
        model_version=model_version,
        elapsed_ms=round((time.perf_counter() - generation_started) * 1000),
        pipeline_elapsed_ms=round((time.perf_counter() - request_started) * 1000),
    )

    return {
        "answer": answer,
        "sources": sources,
        "usage": {
            "input_tokens": input_tokens,
            "output_tokens": generation_usage["output_tokens"],
            "total_tokens": generation_usage["total_tokens"],
            "model": settings.gemini_model,
            "model_version": model_version,
        },
    }
