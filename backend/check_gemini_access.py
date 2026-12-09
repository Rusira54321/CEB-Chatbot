"""List Gemini models visible to this API key and test the configured model."""

import sys
from pathlib import Path

# Allow running this file from inside backend/ with: python check_gemini_access.py
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from google import genai
from google.genai import errors as genai_errors

from backend.config import settings


def main() -> int:
    if not settings.gemini_api_key:
        print("GEMINI_API_KEY is missing. Add it to backend/.env and try again.")
        return 1

    client = genai.Client(api_key=settings.gemini_api_key)

    print("Models listed for this API key:")
    try:
        listed_models = list(client.models.list())
    except Exception as exc:
        print(f"Could not list models: {type(exc).__name__}: {exc}")
        return 1

    for model in listed_models:
        print(
            f"- {getattr(model, 'name', 'unknown')} | "
            f"supported_actions={getattr(model, 'supported_actions', None)}"
        )

    print(f"\nTesting Interactions API with configured model: {settings.gemini_model}")
    try:
        interaction = client.interactions.create(
            model=settings.gemini_model,
            input="Reply with OK.",
            store=False,
            generation_config={"max_output_tokens": 256},
        )
    except genai_errors.APIError as exc:
        print(
            "Interactions API request failed: "
            f"HTTP {getattr(exc, 'code', 'unknown')} "
            f"{getattr(exc, 'status', '')}: {getattr(exc, 'message', str(exc))}"
        )
        return 1
    except Exception as exc:
        print(f"Interactions API request failed: {type(exc).__name__}: {exc}")
        return 1

    output = (getattr(interaction, "output_text", None) or "").strip()
    print(f"Interaction status: {getattr(interaction, 'status', 'unknown')}")
    if not output:
        print("The API returned no output text. Check the interaction status and retry later.")
        return 1

    print(f"Interaction succeeded. Model response: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
