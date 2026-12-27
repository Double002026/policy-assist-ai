
from app.services.embeddings import embed_text
from app.services.vector_store import get_collection


def retrieve_documents(
    question: str, top_k: int = 3
) -> list[dict]:

    collection = get_collection()

    if collection.count() == 0:
        return []

    query_embedding = embed_text(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved.append({
            "content": document,
            "source": metadata["source"],
            "section": metadata["section"],
            "distance": float(distance)
        })

    return retrieved


if __name__ == "__main__":
    results = retrieve_documents(
        "Does homeowners insurance cover burst pipes?"
    )

    for result in results:
        print(result)
