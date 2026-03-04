from langchain_community.vectorstores import FAISS
from app.ingestion.embedding_model import load_embedding_model
from app.core.config import VECTOR_STORE_DIR


def load_dense_retriever(vector_store_path=VECTOR_STORE_DIR, k=8):

    embeddings = load_embedding_model()

    vectorstore = FAISS.load_local(
        vector_store_path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )

    return retriever