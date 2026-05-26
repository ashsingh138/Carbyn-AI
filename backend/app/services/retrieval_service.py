import os
from langchain_community.vectorstores import Chroma

from app.ingest.create_embeddings import (
    get_embedding_model
)


CHROMA_DB_DIR = "app/database/chroma_db"


class RetrievalService:

    def __init__(self):

        embeddings = get_embedding_model()

        self.vectorstore = Chroma(
            persist_directory=CHROMA_DB_DIR,
            embedding_function=embeddings
        )

    def retrieve_context(
        self,
        query: str,
        k: int = 3
    ):

        docs = self.vectorstore.similarity_search(
            query,
            k=k
        )

        contexts = []

        citations = []

        for doc in docs:

            # Main chunk text
            contexts.append(
                doc.page_content
            )

            # Metadata
            source = doc.metadata.get(
                "source",
                "Unknown Source"
            )
            source = os.path.basename(source)

            page = doc.metadata.get(
                "page",
                "Unknown Page"
            )

            citations.append(
                f"{source} (Page {page})"
            )

        context_text = "\n\n".join(
            contexts
        )

        unique_citations = list(
            set(citations)
        )

        return {
            "context": context_text,
            "citations": unique_citations
        }


retrieval_service = RetrievalService()