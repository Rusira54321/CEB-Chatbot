"""Ingest and retrieve the application-instructions chunks in the CEB ChromaDB.

Run manually from the project directory with:
    python ingest_instructions_to_complete_application.py
    python ingest_instructions_to_complete_application.py "What should I enter for item 14?"

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these chunks without replacing unrelated records.
"""

from Embedding import EmbeddingService
from annexure_1_application_instructions_chunks import APPLICATION_INSTRUCTIONS_CHUNKS
from vector_store import ChromaVectorStore


def main() -> None:

    chunks = APPLICATION_INSTRUCTIONS_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    print(f"Creating embeddings for {len(documents)} application-instructions chunks...")
    embedding_service = EmbeddingService()
    embeddings = embedding_service.encode(text=documents)

    store = ChromaVectorStore(
        persist_directory="./chroma_db",
        collection_name="ceb_knowledge_base",
    )
    store.add_documents(
        doc_ids=doc_ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"Stored {len(doc_ids)} application-instructions chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")
    

    print(f"Successfully stored all {len(chunks)} chunks!")

    embedding_service = EmbeddingService()
    vector_store = ChromaVectorStore(
            persist_directory="./chroma_db",
            collection_name="ceb_knowledge_base",
        )
    print(f"Total documents in ChromaDB collection: {vector_store.count()}")
    
    # ---------------------------------------------------------
    # STEP 4: Test Semantic Search against Stored Chunks
    # ---------------------------------------------------------
    print("\n" + "=" * 65)
    print("STEP 4: Testing Semantic Search against Stored Chunks")
    print("=" * 65)
        
    test_query = "Can you provide the form to apply for the new electricity connection?"
    print(f"User Query: '{test_query}'")
    query_vector = embedding_service.encode(text=test_query)
    results = vector_store.query(query_embedding=query_vector, n_results=3)
    print(results)

if __name__ == "__main__":
    main()