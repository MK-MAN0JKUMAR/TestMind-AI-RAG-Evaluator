from typing import Any

from src.retrievers.base import BaseRetriever


class FAISSRetriever(BaseRetriever):

    def __init__(self, resources):

        self.vector_store = resources["faiss"]

    def retrieve(
        self,
        question: str,
        k: int = 3,
        metadata_filter: dict | None = None,
    ):

        search_kwargs: dict[str, Any] = {
            "k": k
        }

        if metadata_filter:

            search_kwargs["filter"] = metadata_filter

        return self.vector_store.similarity_search_with_score(
            question,
            **search_kwargs
        )