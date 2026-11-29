"""Add Visit Our Power Plants content to the existing CEB Chroma collection.

Run from the project directory with: python ingest_power_plants.py
Stable, separate IDs make this safe to re-run without replacing other sections.
"""

import re

from Embedding import EmbeddingService
from power_plant_chunks import POWER_PLANT_CHUNKS
from vector_store import ChromaVectorStore


def main() -> None:
    clean_content = [
        re.sub(r"[ \t]+", " ", chunk["content"].strip())
        for chunk in POWER_PLANT_CHUNKS
    ]
    documents = [
        f"{chunk['title']}\n\n{content}"
        for chunk, content in zip(POWER_PLANT_CHUNKS, clean_content)
    ]
    metadatas = [
        {
            "source": chunk["source"],
            "title": chunk["title"],
            "category": chunk["category"],
            "language": "en",
        }
        for chunk in POWER_PLANT_CHUNKS
    ]
    doc_ids = [chunk["id"] for chunk in POWER_PLANT_CHUNKS]

    print(f"Creating embeddings for {len(documents)} power plant documents...")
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
    print(f"Stored {len(doc_ids)} power plant documents.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")


if __name__ == "__main__":
    main()
