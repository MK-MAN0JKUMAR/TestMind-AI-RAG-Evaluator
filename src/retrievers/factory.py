from src.retrievers.faiss_retriever import FAISSRetriever
from src.retrievers.hybrid_retriever import HybridRetriever
from src.retrievers.parent_document_retriever import ParentDocumentRetriever


class RetrieverFactory:

    @staticmethod
    def get_retriever(
        resources,
        strategy: str = "faiss",
    ):

        strategy = strategy.lower()

        if strategy == "faiss":

            retriever = FAISSRetriever(resources)

        elif strategy == "hybrid":

            retriever = HybridRetriever(resources)

        else:

            raise ValueError(
                f"Unsupported retrieval strategy: {strategy}"
            )

        parent_retriever = ParentDocumentRetriever(
            resources["documents"]
        )

        return retriever, parent_retriever