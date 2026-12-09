"""Google Gen AI SDK client for Gemini token counting and interactions."""

import logging
from typing import Any

from google import genai
from google.genai import errors as genai_errors
from google.genai import types

from backend.config import settings
from backend.errors import PipelineError
from backend.observability import event_log


class GeminiClient:
    def __init__(self) -> None:
        # Construct one SDK client for reuse across all RAG prompt stages.
        self.client = (
            genai.Client(
                api_key=settings.gemini_api_key,
                http_options=types.HttpOptions(
                    timeout=settings.gemini_timeout_seconds * 1000,
                    # Avoid retry bursts against the free-tier API. One
                    # Interactions failure is followed by one endpoint fallback.
                    retry_options=types.HttpRetryOptions(
                        attempts=1,
                        initial_delay=1.0,
                        max_delay=4.0,
                        exp_base=2.0,
                        jitter=1.0,
                        # Handle 429 and 503 explicitly instead of retrying them
                        # invisibly and consuming more model requests.
                        http_status_codes=[408, 500, 502, 504],
                    ),
                ),
            )
            if settings.gemini_api_key
            else None
        )

    def _client_or_raise(self):
        if self.client is None:
            raise PipelineError(
                "missing_gemini_api_key",
                "Set GEMINI_API_KEY in backend/.env, then restart the backend.",
                503,
            )
        return self.client

    @staticmethod
    def _status_code(exc: Exception) -> int | None:
        """Read an HTTP status from either Google SDK errors or wrapped errors."""
        for candidate in (
            getattr(exc, "code", None),
            getattr(exc, "status_code", None),
            getattr(getattr(exc, "response", None), "status_code", None),
        ):
            try:
                if candidate is not None:
                    return int(candidate)
            except (TypeError, ValueError):
                continue
        return None

    @staticmethod
    def _translate_api_error(exc: Exception) -> PipelineError:
        status_code = GeminiClient._status_code(exc)
        if status_code == 429:
            return PipelineError(
                "gemini_quota_exceeded",
                "Gemini's request or daily quota was reached. Check your AI Studio rate limits and retry after the reset.",
                429,
            )
        if status_code == 503:
            return PipelineError(
                "gemini_service_unavailable",
                "Gemini is temporarily unavailable. Please try again shortly.",
                503,
            )
        if status_code == 529:
            return PipelineError(
                "gemini_service_overloaded",
                "Gemini is currently overloaded. Please try again shortly.",
                503,
            )
        if not isinstance(exc, genai_errors.APIError):
            if "timeout" in type(exc).__name__.lower():
                return PipelineError(
                    "gemini_timeout", "The language model took too long to respond.", 504
                )
            return PipelineError(
                "gemini_connection_error", "Could not connect to the language model.", 502
            )
        if status_code in (401, 403):
            return PipelineError(
                "gemini_access_denied",
                "Gemini API access failed. Check the API key and model access.",
                502,
            )
        if status_code == 404:
            return PipelineError(
                "gemini_model_unavailable",
                "The configured Gemini model is unavailable to this API project.",
                502,
            )
        if status_code in (408, 504):
            return PipelineError(
                "gemini_timeout", "The language model took too long to respond.", 504
            )
        return PipelineError(
            "gemini_request_failed",
            "The language model request failed. Check backend logs and Gemini status.",
            502,
        )

    def _generate_content_fallback(
        self,
        client: Any,
        system_instruction: str,
        prompt: str,
        stage: str,
        max_output_tokens: int,
    ) -> tuple[Any, str]:
        """Use generateContent when Interactions fails or returns no usable text."""
        event_log(
            logging.WARNING,
            "gemini_generate_content_fallback_started",
            stage=stage,
            model=settings.gemini_model,
        )
        try:
            response = client.models.generate_content(
                model=settings.gemini_model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    max_output_tokens=max_output_tokens,
                ),
            )
        except Exception as exc:
            event_log(
                logging.ERROR,
                "gemini_generate_content_fallback_failed",
                stage=stage,
                exception_type=type(exc).__name__,
                http_status=self._status_code(exc),
                provider_status=getattr(exc, "status", None),
                provider_message=(getattr(exc, "message", None) or "")[:500],
            )
            raise self._translate_api_error(exc) from exc

        return response, (getattr(response, "text", None) or "").strip()

    def generate_text(
        self,
        system_instruction: str,
        prompt: str,
        stage: str,
        max_output_tokens: int = 256,
        response_format: dict[str, Any] | None = None,
    ) -> tuple[str, str | None, dict[str, int | None]]:
        """Generate one stateless response with the supplied system instruction."""
        client = self._client_or_raise()
        response_transport = "interactions"
        fallback_text = None
        try:
            request_options: dict[str, Any] = {
                "model": settings.gemini_model,
                "system_instruction": system_instruction,
                "input": prompt,
                "generation_config": {"max_output_tokens": max_output_tokens},
                # The frontend sends history explicitly; avoid storing chat turns at Google.
                "store": False,
            }
            if response_format is not None:
                request_options["response_format"] = response_format
            interaction = client.interactions.create(
                **request_options,
            )
        except Exception as exc:
            status_code = self._status_code(exc)
            event_log(
                logging.WARNING,
                "gemini_interactions_request_failed",
                stage=stage,
                exception_type=type(exc).__name__,
                http_status=status_code,
                provider_status=getattr(exc, "status", None),
                provider_message=(getattr(exc, "message", None) or "")[:500],
                is_google_api_error=isinstance(exc, genai_errors.APIError),
            )
            if status_code != 503 or response_format is not None:
                raise self._translate_api_error(exc) from exc

            # The model list reports generateContent support, so use that endpoint
            # as an automatic recovery path when Interactions returns HTTP 503.
            interaction, fallback_text = self._generate_content_fallback(
                client,
                system_instruction,
                prompt,
                stage,
                max_output_tokens,
            )
            response_transport = "generate_content_fallback"

        interaction_status = getattr(interaction, "status", None)
        text = fallback_text if response_transport == "generate_content_fallback" else (
            getattr(interaction, "output_text", None) or ""
        ).strip()
        if not text and response_transport == "interactions" and response_format is None:
            event_log(
                logging.WARNING,
                "gemini_interactions_returned_no_text",
                stage=stage,
                response_status=interaction_status,
                output_token_count=getattr(
                    getattr(interaction, "usage", None), "total_output_tokens", None
                ),
            )
            interaction, fallback_text = self._generate_content_fallback(
                client,
                system_instruction,
                prompt,
                stage,
                max_output_tokens,
            )
            response_transport = "generate_content_fallback"

        text = fallback_text if response_transport == "generate_content_fallback" else text
        usage = (
            getattr(interaction, "usage_metadata", None)
            if response_transport == "generate_content_fallback"
            else getattr(interaction, "usage", None)
        )
        steps = getattr(interaction, "steps", None) or []
        error = getattr(interaction, "error", None)

        def field(value: Any, name: str) -> Any:
            return value.get(name) if isinstance(value, dict) else getattr(value, name, None)

        error_details = None
        if error is not None:
            error_details = {
                key: field(error, key)
                for key in ("code", "status", "type", "message")
                if field(error, key) is not None
            }
            if isinstance(error_details.get("message"), str):
                error_details["message"] = error_details["message"][:500]

        step_summary = []
        for step in steps:
            contents = field(step, "content") or []
            step_summary.append(
                {
                    "type": field(step, "type"),
                    "content_types": [field(item, "type") for item in contents],
                }
            )

        response_diagnostics = {
            "stage": stage,
            "transport": response_transport,
            "response_status": getattr(interaction, "status", None)
            or ("completed" if text else "empty"),
            "model": getattr(interaction, "model", None) or settings.gemini_model,
            "interaction_id": getattr(interaction, "id", None),
            "output_text_chars": len(text),
            "output_token_count": getattr(
                usage,
                "candidates_token_count"
                if response_transport == "generate_content_fallback"
                else "total_output_tokens",
                None,
            ),
            "total_token_count": getattr(
                usage,
                "total_token_count"
                if response_transport == "generate_content_fallback"
                else "total_tokens",
                None,
            ),
            "steps": step_summary,
            "error": error_details,
            "max_output_tokens": max_output_tokens,
        }
        event_log(
            logging.INFO if text else logging.WARNING,
            "gemini_generation_response" if text else "gemini_empty_generation_response",
            **response_diagnostics,
        )
        if not text:
            raise PipelineError(
                "gemini_empty_response",
                "The language model returned an empty response. Check backend logs for Gemini response diagnostics.",
                502,
            )

        usage_summary = {
            "input_tokens": getattr(
                usage,
                "prompt_token_count" if response_transport == "generate_content_fallback" else "total_input_tokens",
                None,
            ),
            "output_tokens": getattr(
                usage,
                "candidates_token_count" if response_transport == "generate_content_fallback" else "total_output_tokens",
                None,
            ),
            "total_tokens": getattr(
                usage,
                "total_token_count" if response_transport == "generate_content_fallback" else "total_tokens",
                None,
            ),
        }
        model_version = getattr(interaction, "model", None) or settings.gemini_model
        return text, model_version, usage_summary

    def count_input_tokens(self, system_instruction: str, prompt: str) -> int:
        """Count system instructions and user prompt with Gemini's SDK countTokens API."""
        client = self._client_or_raise()
        try:
            count_response = client.models.count_tokens(
                model=settings.gemini_model,
                contents=[system_instruction, prompt],
            )
        except Exception as exc:
            raise self._translate_api_error(exc) from exc

        count = getattr(count_response, "total_tokens", None)
        if not isinstance(count, int) or count < 0:
            raise PipelineError(
                "gemini_token_count_missing",
                "Gemini did not return a prompt token count.",
                502,
            )
        return count


gemini_client = GeminiClient()
