"""Ingest the CEB Retail RTSPV application-process chunk into ChromaDB.

Run manually from the project directory with:
    python ingest_retail_rtspv_application_process.py

Uses the existing EmbeddingService and persistent CEB collection. The stable
chunk ID lets repeated runs upsert this record without replacing other records.
"""

from Embedding import EmbeddingService
from retail_rtspv_application_process_chunks import (
    RETAIL_RTSPV_APPLICATION_PROCESS_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = RETAIL_RTSPV_APPLICATION_PROCESS_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    print(f"Creating embeddings for {len(documents)} Retail RTSPV process chunk...")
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

    print(f"Stored {len(doc_ids)} Retail RTSPV process chunk.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")


if __name__ == "__main__":
    main()
