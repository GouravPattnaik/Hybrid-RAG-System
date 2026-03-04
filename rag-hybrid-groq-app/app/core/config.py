import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

DATA_DIR = os.path.join(BASE_DIR, "data")

UPLOAD_DIR = os.path.join(DATA_DIR, "uploaded_docs")

VECTOR_STORE_DIR = os.path.join(DATA_DIR, "vector_store")

SPARSE_INDEX_DIR = os.path.join(DATA_DIR, "sparse_index")