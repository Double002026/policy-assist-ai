
from openai import OpenAI
from app.config import EMBEDDING_MODEL


def embed_text(text: str) -> list[float]:
    client = OpenAI()

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding


if __name__ == "__main__":
    result = embed_text(
        "Water damage caused by a burst pipe."
    )

    print("Dimensions:", len(result))
    print("First 5 values:", result[:5])
