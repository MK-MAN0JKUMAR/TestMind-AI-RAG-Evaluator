from abc import ABC, abstractmethod


class BaseReranker(ABC):

    @abstractmethod
    def rerank(
        self,
        question: str,
        documents: list,
        top_k: int,
    ):
        """
        Rerank retrieved documents.
        """
        pass