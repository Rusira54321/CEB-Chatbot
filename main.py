"""
Complete Pipeline Runner
------------------------
1. Loads CEB power plant chunks from chunks.py (JSONL format).
2. Generates semantic embeddings for each chunk's text with BAAI/bge-m3.
3. Persists all chunks with metadata into persistent ChromaDB.
4. Demonstrates semantic search query against stored chunks.
"""

import json
import re
from pathlib import Path

from Embedding import EmbeddingService
from vector_store import ChromaVectorStore


# ---------------------------------------------------------------------------
# Parse chunks.py  –  each non-blank line is a JSON object with:
#   "id"       → unique identifier for the chunk
#   "text"     → the content to embed
#   "metadata" → dict containing at minimum "source_document"
# ---------------------------------------------------------------------------
def load_chunks(filepath: str = "chunks.py") -> list[dict]:
    chunks = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                chunks.append(json.loads(line))
    return chunks


def main() -> None:

    # ---------------------------------------------------------
    # STEP 1: Load & Prepare Chunks from chunks.py
    # ---------------------------------------------------------
    all_chunks = load_chunks("chunks.py")

    print("=" * 65)
    print(f"STEP 1: Preparing {len(all_chunks)} Chunks for Ingestion")
    print("=" * 65)

    # Clean the text: collapse multiple spaces/tabs into one
    documents = [
        re.sub(r"[ \t]+", " ", chunk["text"].strip())
        for chunk in all_chunks
    ]
  
    # Build metadata – use the chunk's own id as the title since chunks.py
    # doesn't have a separate title field
    metadatas = [
        {
            "source": chunk["metadata"].get("source_document", "CEB Generation Network"),
            "document_year": str(chunk["metadata"].get("document_year", "")),
            "page": str(chunk["metadata"].get("page", "")),
            "language": "en",
        }
        for chunk in all_chunks
    ]

    # Use the chunk's own stable ID directly
    doc_ids = [chunk["id"] for chunk in all_chunks]
    
    print(f"Prepared {len(documents)} documents with metadata.")
    for i, (doc_id, doc) in enumerate(zip(doc_ids, documents)):
        preview = doc[:80].replace("\n", " ")
        print(f"  [{i+1:02d}] {doc_id}: {preview}...")

    # ---------------------------------------------------------
    # STEP 2: Generate Vector Embeddings
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 2: Generating Embeddings with BAAI/bge-m3...")
    print("=" * 65)

    print("-----------------------------------------")
    print(documents)
    print("-----------------------------------------")
    print(metadatas)
    print("-----------------------------------------")
    print("-----------------------------------------")
    print(doc_ids)
    print("-----------------------------------------")
    
    embedding_service = EmbeddingService()
    embeddings = embedding_service.encode(text=documents)
    print(f"Generated Embeddings Shape: {embeddings.shape}")
    # Expected: (N, 1024) → N chunks, each with a 1024-dim vector

    # ---------------------------------------------------------
    # STEP 3: Store in Persistent ChromaDB
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 3: Storing Chunks in Persistent ChromaDB...")
    print("=" * 65)

    vector_store = ChromaVectorStore(
        persist_directory="./chroma_db",
        collection_name="ceb_knowledge_base",
    )

    vector_store.add_documents(
        doc_ids=doc_ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"Successfully stored all {len(all_chunks)} chunks!")
    print(f"Total documents in ChromaDB collection: {vector_store.count()}")

    # ---------------------------------------------------------
    # STEP 4: Test Semantic Search against Stored Chunks
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 4: Testing Semantic Search against Stored Chunks")
    print("=" * 65)
    
    test_query = "What is the total capacity of Victoria Power Station?"
    print(f"User Query: '{test_query}'")

    embedding_service = EmbeddingService()
    query_vector = embedding_service.encode(text=test_query)
    vector_store = ChromaVectorStore(
            persist_directory="./chroma_db",
            collection_name="ceb_knowledge_base",
        )
    results = vector_store.query(query_embedding=query_vector, n_results=3)

    print(results)

    print("\n" + "=" * 65)
    print("SUCCESS: Pipeline completed! Data persisted in ./chroma_db")
    print("=" * 65)
    

if __name__ == "__main__":
    main()