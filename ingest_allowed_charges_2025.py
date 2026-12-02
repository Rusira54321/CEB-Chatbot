"""Ingest the reviewed CEB Allowed Charges for 2025 chunks into ChromaDB.

Run manually from the project directory with:
    python ingest_allowed_charges_2025.py

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these documents without changing other collection data.
"""

from Embedding import EmbeddingService
from allowed_charges_2025_chunks import ALLOWED_CHARGES_2025_CHUNKS
from vector_store import ChromaVectorStore


def main() -> None:
    doc_ids = [chunk["id"] for chunk in ALLOWED_CHARGES_2025_CHUNKS]
    documents = [chunk["content"] for chunk in ALLOWED_CHARGES_2025_CHUNKS]
    metadatas = [chunk["metadata"] for chunk in ALLOWED_CHARGES_2025_CHUNKS]

    print(f"Creating embeddings for {len(documents)} allowed-charge chunks...")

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

    print(f"Stored {len(doc_ids)} allowed-charge chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")
    

if __name__ == "__main__":
    main()
