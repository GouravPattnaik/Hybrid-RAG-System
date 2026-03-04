from app.core.groq_client import groq_chat
from app.reranker.rerank_prompt import build_rerank_prompt


def rerank_documents(query, documents, top_k=5):

    scored_docs = []

    for doc in documents:

        if hasattr(doc, "page_content"):
            text = doc.page_content
        else:
            text = doc

        prompt = build_rerank_prompt(query, text)

        score = groq_chat(prompt)

        try:
            score = float(score.strip())
        except:
            score = 0

        scored_docs.append((score, text))

    ranked = sorted(scored_docs, key=lambda x: x[0], reverse=True)

    return [doc for _, doc in ranked[:top_k]]