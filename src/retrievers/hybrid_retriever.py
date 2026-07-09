from src.evaluation_config import HYBRID_RETRIEVAL
from src.retrievers.base import BaseRetriever
from src.retrievers.faiss_retriever import FAISSRetriever
from src.retrievers.bm25_retriever import BM25Retriever


class HybridRetriever(BaseRetriever):

    def __init__(self, resources):

        self.faiss = FAISSRetriever(resources)

        self.bm25 = BM25Retriever(
            resources["documents"]
        )

    def retrieve(
        self,
        question: str,
        k: int = 3,
        metadata_filter: dict | None = None,
    ):

        faiss_results = self.faiss.retrieve(
            question=question,
            k=k,
            metadata_filter=metadata_filter,
        )

        bm25_results = self.bm25.retrieve(
            question=question,
            k=k,
            metadata_filter=metadata_filter,
        )

        print(f"FAISS Results : {len(faiss_results)}")
        print(f"BM25 Results  : {len(bm25_results)}")

        rrf_k = HYBRID_RETRIEVAL["rrf_k"]

        merged = {}

        # ----------------------------
        # FAISS Ranking
        # ----------------------------

        for rank, (doc, score) in enumerate(faiss_results):

            chunk_id = doc.metadata["chunk_id"]

            rrf_score = 1 / (rrf_k + rank + 1)

            if chunk_id not in merged:

                merged[chunk_id] = {
                    "doc": doc,
                    "score": 0.0,
                }

            merged[chunk_id]["score"] += rrf_score

        # ----------------------------
        # BM25 Ranking
        # ----------------------------

        for rank, (doc, score) in enumerate(bm25_results):

            chunk_id = doc.metadata["chunk_id"]

            rrf_score = 1 / (rrf_k + rank + 1)

            if chunk_id not in merged:

                merged[chunk_id] = {
                    "doc": doc,
                    "score": 0.0,
                }

            merged[chunk_id]["score"] += rrf_score

        ranked = sorted(

            merged.values(),

            key=lambda item: item["score"],

            reverse=True,

        )

        final_results = [

            (
                item["doc"],
                item["score"],
            )

            for item in ranked[:k]

        ]

        print(f"Hybrid Results: {len(final_results)}")

        return final_results