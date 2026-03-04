from rank_bm25 import BM25Okapi
import pickle
import os


def build_sparse_index(chunks, save_path="data/sparse_index"):

    texts = [chunk.page_content for chunk in chunks]

    tokenized_corpus = [text.split() for text in texts]

    bm25 = BM25Okapi(tokenized_corpus)

    os.makedirs(save_path, exist_ok=True)

    with open(f"{save_path}/bm25.pkl", "wb") as f:
        pickle.dump((bm25, texts), f)

    return bm25