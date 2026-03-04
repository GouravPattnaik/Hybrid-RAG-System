import numpy as np


def mmr_selection(query_embedding, doc_embeddings, docs, top_k=5, lambda_param=0.7):

    selected = []
    selected_indices = []

    similarity = np.dot(doc_embeddings, query_embedding)

    first = np.argmax(similarity)

    selected.append(docs[first])
    selected_indices.append(first)

    while len(selected) < top_k:

        mmr_scores = []

        for i in range(len(docs)):

            if i in selected_indices:
                continue

            relevance = similarity[i]

            diversity = max(
                np.dot(doc_embeddings[i], doc_embeddings[j])
                for j in selected_indices
            )

            score = lambda_param * relevance - (1 - lambda_param) * diversity

            mmr_scores.append((score, i))

        _, best_idx = max(mmr_scores)

        selected.append(docs[best_idx])
        selected_indices.append(best_idx)

    return selected