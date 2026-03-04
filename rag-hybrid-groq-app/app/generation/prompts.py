def build_answer_prompt(query, context_chunks):

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful assistant answering questions using the provided context.

Context:
{context}

Question:
{query}

Answer clearly and concisely based only on the context.
If the answer is not present in the context say you could not find it.
"""

    return prompt