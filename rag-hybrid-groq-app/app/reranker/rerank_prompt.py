def build_rerank_prompt(query, document):

    prompt = f"""
You are a retrieval relevance evaluator.

Query:
{query}

Document:
{document}

Score how relevant the document is to the query from 1 to 10.

Only return the number.
"""

    return prompt