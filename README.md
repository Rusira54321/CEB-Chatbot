# CEB Care Chatbot

CEB Care is a conversational assistant that helps Sri Lankan electricity customers find information published by the Ceylon Electricity Board (CEB).

## Why this application is useful

The CEB website contains a large amount of useful information across many pages and links. Finding the right page can take time, especially when a customer is unsure which section contains the answer. CEB Care is being developed to make that information easier and faster to find.

Customers can ask a question in everyday language and ask follow-up questions in the same conversation. The chatbot searches the CEB knowledge base, explains the relevant information, and provides references with clickable links so users can see where the answer came from and visit the original source.

The goal is to reduce the time and effort it takes CEB users to find the information they need.

## How it works

1. A customer asks a question in the chat interface.
2. The backend uses the conversation history to understand follow-up questions and searches the CEB knowledge base for relevant information.
3. Gemini prepares an answer from the retrieved information and includes relevant source references.
4. The frontend displays the answer and clickable source links.

The backend uses BGE-M3 for embeddings and ChromaDB for vector search. The chatbot currently uses the `ceb_knowledge_base` collection stored in `backend/chroma_db`.

## Project structure

- `chatbot frontend/` — React and Vite chat interface.
- `backend/` — Python and FastAPI conversational RAG backend.
- `backend/chroma_db/` — ChromaDB data queried by the backend.
- Root-level `ingest_*.py` and `*_chunks.py` files — scripts and chunk data used to prepare or update the knowledge base.

## Run locally

From the project root, configure `backend/.env` with your Gemini API key and model settings first. Keep the API key in the backend environment file; do not put it in frontend code.

### Start the backend

In PowerShell:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

If the virtual environment already exists, activate it and start Uvicorn without recreating it or reinstalling dependencies.

### Start the frontend

In a second PowerShell window:

```powershell
cd "chatbot frontend"
npm install
npm run dev
```

Open the local URL printed by Vite. Keep both the backend and frontend terminals running while using the chatbot.
