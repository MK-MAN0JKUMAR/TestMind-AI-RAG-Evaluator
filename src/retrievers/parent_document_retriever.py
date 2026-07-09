class ParentDocumentRetriever:

    def __init__(self, documents):

        self.parent_map = {}

        for doc in documents:

            parent_id = doc.metadata["parent_id"]

            self.parent_map.setdefault(
                parent_id,
                []
            ).append(doc)

    def expand(self, retrieved_docs):

        expanded = []

        seen = set()

        for item in retrieved_docs:

            if len(item) == 2:

                doc, retrieval_score = item
                reranker_score = None

            else:

                doc, retrieval_score, reranker_score = item

            print(doc.metadata)
            
            parent_id = doc.metadata["parent_id"]

            if parent_id in seen:
                continue

            seen.add(parent_id)

            parent_chunks = self.parent_map[parent_id]

            content = "\n\n".join(
                chunk.page_content
                for chunk in parent_chunks
            )

            parent_doc = parent_chunks[0]

            parent_doc.page_content = content

            if reranker_score is None:

                expanded.append(
                    (
                        parent_doc,
                        retrieval_score,
                    )
                )

            else:

                expanded.append(
                    (
                        parent_doc,
                        retrieval_score,
                        reranker_score,
                    )
                )

        return expanded