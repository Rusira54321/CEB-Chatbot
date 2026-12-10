"""Ingest the reviewed Standard Construction Costs 2025 chunks into ChromaDB.

Run manually from the project directory with:
    python ingest_standard_construction_costs_2025.py

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these documents without changing other collection data.
"""

from Embedding import EmbeddingService
from standard_construction_costs_2025_chunks import (
    STANDARD_CONSTRUCTION_COSTS_2025_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = STANDARD_CONSTRUCTION_COSTS_2025_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    print(f"Creating embeddings for {len(documents)} construction-cost chunks...")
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

    print(f"Stored {len(doc_ids)} construction-cost chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")

if __name__ == "__main__":
    main()
