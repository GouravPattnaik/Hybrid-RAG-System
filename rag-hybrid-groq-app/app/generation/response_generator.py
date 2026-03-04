from app.core.groq_client import groq_stream
from app.generation.prompts import build_answer_prompt


def stream_answer(query, context_chunks):

    prompt = build_answer_prompt(query, context_chunks)

    for token in groq_stream(prompt):
        yield token