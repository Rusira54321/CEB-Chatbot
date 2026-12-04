"""Ingest CEB's standard service-connection diagram chunks into ChromaDB.

Run manually from the project directory with:
    python ingest_standard_service_connection_arrangements.py

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these three chunks without replacing other records.
"""

from Embedding import EmbeddingService
from standard_service_connection_arrangements_chunks import (
    STANDARD_SERVICE_CONNECTION_ARRANGEMENT_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = STANDARD_SERVICE_CONNECTION_ARRANGEMENT_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    print(f"Creating embeddings for {len(documents)} service-arrangement chunks...")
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

    print(f"Stored {len(doc_ids)} service-arrangement chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")

if __name__ == "__main__":
    main()