# CEB Care chatbot frontend

React and Vite frontend for the Ceylon Electricity Board customer support chatbot. Chat messages are sent to the Python API in `../backend`; each conversation's message history is held in a frontend array for the current browser session. Starting a new conversation creates a fresh history. Refreshing the page clears these in-memory conversations.

## Run locally

```bash
npm install
npm run dev
```

Run the backend at `http://127.0.0.1:8000` at the same time; the Vite dev server proxies `/api` and `/health` to it. The development server prints its local URL. To create a production build, run `npm run build`.
