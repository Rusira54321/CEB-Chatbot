"""
Complete Pipeline Runner
------------------------
1. Loads CEB New Customer chunks from chunks.py.
2. Generates semantic embeddings for each chunk's content with BAAI/bge-m3.
3. Persists all chunks with metadata into persistent ChromaDB.
4. Demonstrates semantic search query against stored chunks.
"""

import re

from chunks import chunks
from Embedding import EmbeddingService
from vector_store import ChromaVectorStore


def main() -> None:

    # ---------------------------------------------------------
    # STEP 1: Load & Prepare Chunks from chunks.py
    # ---------------------------------------------------------
    print("=" * 65)
    print(f"STEP 1: Preparing {len(chunks)} Chunks for Ingestion")
    print("=" * 65)

    # Clean the content: collapse multiple spaces/tabs into one
    documents = [
        re.sub(r"[ \t]+", " ", chunk["content"].strip())
        for chunk in chunks
    ]

    # Build metadata matching the collection's standard fields
    metadatas = [
        {
            "source": chunk["Source"],
            "title": chunk["chunk_name"],
            "category": "Get Electricity Connection",
            "language": "en",
        }
        for chunk in chunks
    ]

    # Use each chunk's unique chunk_id as its ChromaDB document ID
    doc_ids = [chunk["chunk_id"] for chunk in chunks]

    print(f"Prepared {len(documents)} documents with metadata.")
    for i, (doc_id, meta) in enumerate(zip(doc_ids, metadatas), start=1):
        print(f"  [{i:02d}] {doc_id} - {meta['title']}")

    # ---------------------------------------------------------
    # STEP 2: Generate Vector Embeddings
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 2: Generating Embeddings with BAAI/bge-m3...")
    print("=" * 65)


    embedding_service = EmbeddingService()
    embeddings = embedding_service.encode(text=documents)
    print(f"Generated Embeddings Shape: {embeddings.shape}")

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

    print(f"Successfully stored all {len(chunks)} chunks!")
    print(f"Total documents in ChromaDB collection: {vector_store.count()}")

    # ---------------------------------------------------------
    # STEP 4: Test Semantic Search against Stored Chunks
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 4: Testing Semantic Search against Stored Chunks")
    print("=" * 65)

    test_query = "What documents are required to get a new electricity connection?"
    print(f"User Query: '{test_query}'")

    query_vector = embedding_service.encode(text=test_query)
    results = vector_store.query(query_embedding=query_vector, n_results=3)

    print("\n--- Top Matching Chunks ---")
    for rank, (doc_id, meta, doc) in enumerate(
        zip(results["ids"][0], results["metadatas"][0], results["documents"][0]),
        start=1,
    ):
        print(f"\n[Rank {rank}]")
        print(f"  ID     : {doc_id}")
        print(f"  Title  : {meta.get('title', 'N/A')}")
        print(f"  Source : {meta.get('source', 'N/A')}")
        print(f"  Content: {doc[:200]}...")

    print("\n" + "=" * 65)
    print("SUCCESS: Pipeline completed! Data persisted in ./chroma_db")
    print("=" * 65)

if __name__ == "__main__":
    main()
