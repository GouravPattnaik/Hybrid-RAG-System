from collections import defaultdict


def reciprocal_rank_fusion(dense_docs, sparse_docs, k=60):

    scores = defaultdict(float)

    for rank, doc in enumerate(dense_docs):
        scores[doc.page_content] += 1 / (k + rank + 1)

    for rank, doc in enumerate(sparse_docs):
        scores[doc] += 1 / (k + rank + 1)

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return [doc for doc, _ in ranked]


def hybrid_search(query, dense_retriever, sparse_retriever):

    dense_results = dense_retriever.invoke(query)

    sparse_results = sparse_retriever(query)

    fused = reciprocal_rank_fusion(dense_results, sparse_results)

    return fused