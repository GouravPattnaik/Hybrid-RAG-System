import sys
import os

# Ensure project root is in Python path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.append(PROJECT_ROOT)

import streamlit as st

from app.core.config import UPLOAD_DIR
from scripts.build_index import build_index


def upload_document():

    st.subheader("📄 Upload Document")

    uploaded_file = st.file_uploader(
        "Upload a PDF, DOCX, or TXT file",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file is not None:

        os.makedirs(UPLOAD_DIR, exist_ok=True)

        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"Document uploaded: {uploaded_file.name}")

        if st.button("⚙️ Build Index"):

            with st.spinner("Building FAISS and BM25 indexes..."):
                build_index(file_path)

            st.cache_resource.clear()

            st.success("✅ Index built successfully! You can now chat with the document.")