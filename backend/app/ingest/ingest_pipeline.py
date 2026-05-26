import os

from langchain_community.vectorstores import Chroma
from app.ingest.chunk_documents import load_and_chunk_documents
from app.ingest.create_embeddings import get_embedding_model


MANUALS_DIR = "app/data/manuals"

CHROMA_DB_DIR = "app/database/chroma_db"


def ingest_documents():

    all_chunks = []

    for filename in os.listdir(MANUALS_DIR):

        if filename.endswith(".pdf"):

            pdf_path = os.path.join(
                MANUALS_DIR,
                filename
            )

            chunks = load_and_chunk_documents(pdf_path)

            all_chunks.extend(chunks)

            print(f"Ingested: {filename}")

    embeddings = get_embedding_model()

    vectorstore = Chroma.from_documents(
        documents=all_chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR
    )

    vectorstore.persist()

    print("ChromaDB created successfully!")


if __name__ == "__main__":
    ingest_documents()