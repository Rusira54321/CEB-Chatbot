# CEB Care RAG backend

Python API for the conversational RAG pipeline. Its embedding and ChromaDB implementation modules and configuration live in `backend/`. It uses the existing `BAAI/bge-m3` embedding model and persistent ChromaDB collection `ceb_knowledge_base` stored in `backend/chroma_db`. The API only queries the collection; it does not ingest, clear, or update it.

## Setup

From the repository root, create `backend/.env` from `.env.example`, then add your Gemini API key and confirm the input limit shown for your Gemini API model:

```powershell
Copy-Item backend/.env.example backend/.env
```

From the `backend` folder, install dependencies into the active virtual environment:

```powershell
python -m pip install -r requirements.txt
```

Then, still inside `backend`, start the API:

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

The app adds the project root to Python's module search path at startup, so it can load the backend package while started from this folder. Relative `CHROMA_DB_PATH` values are resolved from `backend/`. `EMBEDDING_MODEL_NAME`, `EMBEDDING_USE_FP16`, and `EMBEDDING_MAX_LENGTH` configure BGE-M3 in `backend/.env`.

The first startup loads the existing BGE-M3 model. Check readiness at `http://127.0.0.1:8000/health`.

## Pipeline

`POST /api/chat` accepts the current question, the frontend's in-memory chat history, and a conversation ID. Before each Gemini generation call (query rewrite, optional query shortening, and final answer), it uses the Google Gen AI SDK `client.models.count_tokens` method and rejects that call if its prompt exceeds `GEMINI_INPUT_CONTEXT_WINDOW`. Generation uses stateless Interactions API calls, keeping chat history in the frontend. For the final answer, Gemini receives each chunk's metadata and text and returns JSON containing the answer and a source reference paragraph as HTML. The backend sanitizes that HTML and verifies its link uses the URL stored in that chunk's metadata; the frontend renders the resulting paragraph and clickable link. An over-limit request returns a clear message asking the user to start a new chat. The pipeline also checks the rewritten search query with BGE-M3's tokenizer, embeds it, and retrieves the top three ChromaDB chunks.

Chat history is stored in the frontend's in-memory conversation array. The backend is stateless between requests, so starting a new chat sends empty history. No conversation text, prompts, API keys, or retrieved chunk text are written to logs. Structured JSON logs include request IDs, stage durations, token counts, retrieval counts/distances, model version, and error codes.

## Code map

- `app.py` — FastAPI routes, CORS, security headers, and request logging middleware.
- `config.py` — `.env` loading and validated settings.
- `Embedding.py` and `vector_store.py` — BGE-M3 and ChromaDB implementations.
- `runtime.py` — one-time model and ChromaDB initialization.
- `schemas.py` and `errors.py` — API validation and safe pipeline errors.
- `gemini_client.py` — one Google Gen AI SDK client for token counting and Interactions API generation.
- `rag_pipeline.py` — query rewriting, embedding, retrieval, prompt checks, and answer generation.
- `prompts.py` — query rewriting, shortening, and grounded-answer prompts.
- `observability.py` — request IDs and structured JSON logs.

## Local development note

This configuration is for local development. Before public deployment, add user authentication, server-side conversation storage if required, request rate limiting, and production CORS origins. Keep the Gemini API key only in `backend/.env`; do not put it in a `VITE_` variable or frontend code.
