import sys
import os

# Add the rag-hybrid-groq-app directory to the Python path
directory_path = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(directory_path, ".."))
sys.path.insert(0, project_root)

from app.retrieval.dense_retriever import load_dense_retriever
from app.retrieval.sparse_retriever import load_sparse_retriever
from app.retrieval.hybrid_retriever import hybrid_search


dense = load_dense_retriever()
sparse = load_sparse_retriever()

query = "What is the main topic of the document?"

results = hybrid_search(query, dense, sparse)

print("\nTop Results:\n")

for i, doc in enumerate(results[:5]):
    print(f"\nResult {i+1}\n")
    print(doc[:500])