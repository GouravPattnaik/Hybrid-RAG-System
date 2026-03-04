import sys
import os

# Add the rag-hybrid-groq-app directory to the Python path
directory_path = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(directory_path, ".."))
sys.path.insert(0, project_root)

from app.ingestion.document_loader import load_document
from app.ingestion.text_splitter import split_documents
from app.ingestion.embedding_model import load_embedding_model
from app.ingestion.vector_store import build_faiss_index
from app.ingestion.sparse_index import build_sparse_index


def build_index(file_path):

    print("Loading document...")
    documents = load_document(file_path)

    print("Splitting document...")
    chunks = split_documents(documents)

    print("Loading embedding model...")
    embeddings = load_embedding_model()

    print("Building FAISS index...")
    build_faiss_index(chunks, embeddings)

    print("Building BM25 index...")
    build_sparse_index(chunks)

    print("Index built successfully!")


if __name__ == "__main__":

    file_path = "data/uploaded_docs/sample.pdf"

    build_index(file_path)