from app.core.groq_client import groq_chat
from app.generation.prompts import build_refine_prompt


def enhance_response(query, context_chunks, draft_answer):

    prompt = build_refine_prompt(query, context_chunks, draft_answer)

    improved_answer = groq_chat(prompt)

    return improved_answer