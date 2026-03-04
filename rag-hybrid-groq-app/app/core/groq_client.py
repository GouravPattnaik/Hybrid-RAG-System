import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def load_groq_client():
    return Groq(api_key=os.getenv("GROQ_API_KEY"))


def groq_chat(prompt, model="openai/gpt-oss-120b"):

    client = load_groq_client()

    completion = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return completion.choices[0].message.content


def groq_stream(prompt, model="openai/gpt-oss-120b"):

    client = load_groq_client()

    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        stream=True
    )

    for chunk in stream:

        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content