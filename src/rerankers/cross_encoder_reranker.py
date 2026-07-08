from sentence_transformers import CrossEncoder

from src.evaluation_config import RERANKER
from src.rerankers.base import BaseReranker


class CrossEncoderReranker(BaseReranker):

    _model = None

    def __init__(self):

        if CrossEncoderReranker._model is None:

            CrossEncoderReranker._model = CrossEncoder(
                RERANKER["model"]
            )

        self.model = CrossEncoderReranker._model

    def rerank(
        self,
        question: str,
        documents: list,
        top_k: int,
    ):

        if not documents:
            return []

        pairs = [

            (
                question,
                doc.page_content
            )

            for doc, _ in documents

        ]

        scores = self.model.predict(
            pairs
        )

        ranked = sorted(

            zip(
                documents,
                scores
            ),

            key=lambda x: x[1],

            reverse=True,

        )
                
        return [

            (doc, vector_score)

            for (doc, vector_score), _ in ranked[:top_k]

        ]