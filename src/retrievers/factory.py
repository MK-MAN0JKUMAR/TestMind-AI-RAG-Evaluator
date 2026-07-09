from src.retrievers.faiss_retriever import FAISSRetriever
from src.retrievers.hybrid_retriever import HybridRetriever


class RetrieverFactory:

    @staticmethod
    def get_retriever(
        resources,
        strategy: str = "faiss",
    ):

        strategy = strategy.lower()

        if strategy == "faiss":

            return FAISSRetriever(
                resources
            )

        if strategy == "hybrid":

            return HybridRetriever(
                resources
            )

        raise ValueError(
            f"Unsupported retrieval strategy: {strategy}"
        )