from rank_bm25 import BM25Okapi

from src.retrievers.base import BaseRetriever


class BM25Retriever(BaseRetriever):

    def __init__(self, documents):

        self.documents = documents

        self.tokenized_documents = [
            doc.page_content.lower().split()
            for doc in documents
        ]

        self.bm25 = BM25Okapi(
            self.tokenized_documents
        )

    def retrieve(
        self,
        question: str,
        k: int = 3,
        metadata_filter: dict | None = None,
    ):

        tokens = question.lower().split()

        scores = self.bm25.get_scores(
            tokens
        )

        ranked = sorted(
            zip(self.documents, scores),
            key=lambda x: x[1],
            reverse=True,
        )

        if metadata_filter:

            ranked = [
                (doc, score)
                for doc, score in ranked
                if all(
                    doc.metadata.get(key) == value
                    for key, value in metadata_filter.items()
                )
            ]

        return ranked[:k]