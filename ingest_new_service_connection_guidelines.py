"""Ingest CEB's new-service-connection guideline chunks into ChromaDB.

Run manually from the project directory with:
    python ingest_new_service_connection_guidelines.py

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these chunks without replacing unrelated records.
"""

from Embedding import EmbeddingService
from new_service_connection_guidelines_chunks import (
    NEW_SERVICE_CONNECTION_GUIDELINES_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = NEW_SERVICE_CONNECTION_GUIDELINES_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    print(f"Creating embeddings for {len(documents)} service-guideline chunks...")
    embeddings = EmbeddingService().encode(text=documents)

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

    print(f"Stored {len(doc_ids)} service-guideline chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")

if __name__ == "__main__":
    main()