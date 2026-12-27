
from app.services.retrieval import retrieve_documents
from app.services.llm import generate_answer


def answer_question(question: str) -> dict:

    documents = retrieve_documents(question)

    if not documents:
        return {
            "question": question,
            "answer": "No policy documents are available.",
            "retrieved_sources": []
        }

    context = "\n\n".join(
        f"[{i}] {doc['source']}\n{doc['content']}"
        for i, doc in enumerate(documents, start=1)
    )

    answer = generate_answer(question, context)

    sources = [
        {
            "citation": i,
            "source": doc["source"],
            "section": doc["section"],
            "distance": doc["distance"]
        }
        for i, doc in enumerate(documents, start=1)
    ]

    return {
        "question": question,
        "answer": answer,
        "retrieved_sources": sources
    }
