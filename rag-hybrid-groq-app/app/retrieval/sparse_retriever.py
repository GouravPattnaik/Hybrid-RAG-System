import pickle
import os

from app.core.config import SPARSE_INDEX_DIR


def load_sparse_retriever(k=8):

    index_path = os.path.join(SPARSE_INDEX_DIR, "bm25.pkl")

    if not os.path.exists(index_path):
        raise FileNotFoundError(
            "BM25 index not found. Please upload a document and build the index first."
        )

    with open(index_path, "rb") as f:
        bm25, texts = pickle.load(f)

    def retrieve(query):

        tokenized_query = query.split()

        scores = bm25.get_scores(tokenized_query)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )

        results = []

        for idx in ranked_indices[:k]:
            results.append(texts[idx])

        return results

    return retrieve