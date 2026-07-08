from src.rerankers.cross_encoder_reranker import (
    CrossEncoderReranker,
)


class RerankerFactory:

    @staticmethod
    def get_reranker():

        return CrossEncoderReranker()