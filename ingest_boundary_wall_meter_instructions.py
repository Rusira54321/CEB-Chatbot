"""Ingest the boundary-wall meter instructions chunk into the CEB ChromaDB.

Run manually from the project directory with:
    python ingest_boundary_wall_meter_instructions.py

Uses the existing EmbeddingService and persistent CEB collection. The stable ID
allows repeated runs to upsert this chunk without replacing unrelated records.
"""

from Embedding import EmbeddingService
from boundary_wall_meter_instructions_chunks import (
    BOUNDARY_WALL_METER_INSTRUCTION_CHUNKS,
)
from vector_store import ChromaVectorStore


def main() -> None:
    chunks = BOUNDARY_WALL_METER_INSTRUCTION_CHUNKS
    doc_ids = [chunk["id"] for chunk in chunks]
    documents = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    
    
    print(f"Creating embeddings for {len(documents)} meter-instruction chunk...")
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
   
    print(f"Stored {len(doc_ids)} meter-instruction chunk.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")
    
if __name__ == "__main__":
    main()