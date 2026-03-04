import streamlit as st
import os

from app.core.config import VECTOR_STORE_DIR
from app.generation.rag_pipeline import RAGPipeline


@st.cache_resource
def load_rag_pipeline():
    return RAGPipeline()


def chat_interface():

    st.subheader("💬 Chat With Your Document")

    index_path = os.path.join(VECTOR_STORE_DIR, "index.faiss")

    if not os.path.exists(index_path):
        st.warning("⚠️ Upload a document and build the index first.")
        return

    rag = load_rag_pipeline()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_prompt = st.chat_input("Ask something about the document")

    if user_prompt:

        st.session_state.messages.append(
            {"role": "user", "content": user_prompt}
        )

        with st.chat_message("user"):
            st.markdown(user_prompt)

        with st.chat_message("assistant"):

            placeholder = st.empty()

            full_response = ""

            stream, docs = rag.stream(user_prompt)

            for chunk in stream:
                full_response += chunk
                placeholder.markdown(full_response + "▌")

            placeholder.markdown(full_response)

        st.session_state.messages.append(
            {"role": "assistant", "content": full_response}
        )

        with st.expander("📚 Retrieved Context"):
            for doc in docs:
                if hasattr(doc, "page_content"):
                    st.write(doc.page_content[:400])
                else:
                    st.write(doc[:400])