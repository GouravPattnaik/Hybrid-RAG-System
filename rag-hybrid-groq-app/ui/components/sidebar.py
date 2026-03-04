import streamlit as st


def render_sidebar():

    st.sidebar.title("📚 Hybrid RAG System")

    st.sidebar.markdown("""
This system uses:

• FAISS Dense Retrieval  
• BM25 Sparse Retrieval  
• Hybrid Retrieval  
• RRF Fusion  
• LLM Re-ranking  
• Groq LLM Streaming  
""")