"""Index official Existing Customer forms and application links in ChromaDB.

Run from the project directory with: python ingest_existing_customer.py
Each resource has a stable EC_ ID and retains its direct PDF or application URL.
"""

import re

from Embedding import EmbeddingService
from existing_customer_resources import (
    APPLICATIONS_PAGE,
    EXISTING_CUSTOMER_RESOURCES,
)
from vector_store import ChromaVectorStore


def main() -> None:
    clean_purposes = [
        re.sub(r"[ \t]+", " ", resource["purpose"].strip())
        for resource in EXISTING_CUSTOMER_RESOURCES
    ]
    documents = [
        f"{resource['title']}\n\nPurpose: {purpose}"
        for resource, purpose in zip(EXISTING_CUSTOMER_RESOURCES, clean_purposes)
    ]
    metadatas = []
    for resource in EXISTING_CUSTOMER_RESOURCES:
        metadata = {
            "source": resource.get("source", APPLICATIONS_PAGE),
            "title": resource["title"],
            "category": "Existing Customer",
            "resource_type": resource["type"],
            "target_url": resource["url"],
            "language": "en",
        }
        if resource["type"] == "pdf":
            metadata["pdf_url"] = resource["url"]
        metadatas.append(metadata)

    doc_ids = [resource["id"] for resource in EXISTING_CUSTOMER_RESOURCES]

    print(f"Creating embeddings for {len(documents)} Existing Customer resources...")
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
    print(f"Stored {len(doc_ids)} Existing Customer resources.")
    print(f"Total documents in ceb_knowledge_base: {store.count()}")


if __name__ == "__main__":
    main()
