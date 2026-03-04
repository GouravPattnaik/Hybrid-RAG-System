from langchain_community.vectorstores import FAISS
import os
from app.core.config import VECTOR_STORE_DIR


def build_faiss_index(chunks, embeddings, save_path = VECTOR_STORE_DIR):

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    os.makedirs(save_path, exist_ok=True)

    vectorstore.save_local(save_path)

    return vectorstore