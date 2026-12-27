
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from app.config import DOCUMENTS_PATH
from app.services.embeddings import embed_text
from app.services.vector_store import get_collection


def ingest_documents():
    collection = get_collection()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    for file in sorted(DOCUMENTS_PATH.glob("*.txt")):
        text = file.read_text(encoding="utf-8")

        sections = text.strip().split("\n\n")
        policy_header = sections[0]

        for section_number, section in enumerate(
            sections[1:], start=1
        ):
            chunks = splitter.split_text(section)

            for chunk_number, chunk in enumerate(chunks):
                content = policy_header + "\n\n" + chunk

                embedding = embed_text(content)

                collection.upsert(
                    ids=[
                        f"{file.stem}-{section_number}-{chunk_number}"
                    ],
                    embeddings=[embedding],
                    documents=[content],
                    metadatas=[{
                        "source": file.name,
                        "section": section_number,
                        "chunk": chunk_number
                    }]
                )

                print(
                    f"Stored: {file.name}, "
                    f"section {section_number}, "
                    f"chunk {chunk_number}"
                )

    print("Total stored chunks:", collection.count())


if __name__ == "__main__":
    ingest_documents()

