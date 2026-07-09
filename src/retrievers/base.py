from abc import ABC, abstractmethod


class BaseRetriever(ABC):

    @abstractmethod
    def retrieve(
        self,
        question: str,
        k: int = 3,
        metadata_filter: dict | None = None,
    ):
        """
        Retrieve relevant documents.
        """
        pass