"""Ingest the CEB Standard Agreement for Electricity Supply chunks into ChromaDB.

Run manually from the project directory with:
    python ingest_standard_agreement_electricity_supply.py

Uses the existing EmbeddingService and persistent CEB collection. Stable IDs
make repeated runs upsert these chunks without replacing unrelated records.
"""

from Embedding import EmbeddingService
from standard_agreement_electricity_supply_chunks import (
    STANDARD_AGREEMENT_ELECTRICITY_SUPPLY_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = STANDARD_AGREEMENT_ELECTRICITY_SUPPLY_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]
    print(f"Creating embeddings for {len(documents)} agreement chunks...")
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

    print(f"Stored {len(doc_ids)} agreement chunks.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")

if __name__ == "__main__":
    main()