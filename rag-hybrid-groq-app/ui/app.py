import sys
import os

# ---------------------------------------------------
# Add project root to Python path
# This allows imports like: app.core.config
# ---------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

import streamlit as st

# UI Components
from ui.components.upload import upload_document
from ui.components.chat import chat_interface
from ui.components.sidebar import render_sidebar


# ---------------------------------------------------
# Streamlit Page Config
# ---------------------------------------------------
st.set_page_config(
    page_title="Hybrid RAG Document Chat",
    page_icon="🧠",
    layout="wide"
)


# ---------------------------------------------------
# App Title
# ---------------------------------------------------
st.title("🧠 Hybrid RAG Document Chat")


# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------
render_sidebar()


# ---------------------------------------------------
# Main Tabs
# ---------------------------------------------------
tab1, tab2 = st.tabs(["📄 Upload Document", "💬 Chat with Document"])


# ---------------------------------------------------
# Upload Tab
# ---------------------------------------------------
with tab1:
    upload_document()


# ---------------------------------------------------
# Chat Tab
# ---------------------------------------------------
with tab2:
    chat_interface()