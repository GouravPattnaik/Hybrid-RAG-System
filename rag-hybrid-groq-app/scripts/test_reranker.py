import sys
import os

# Add the rag-hybrid-groq-app directory to the Python path
directory_path = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(directory_path, ".."))
sys.path.insert(0, project_root)

from app.retrieval.dense_retriever import load_dense_retriever
from app.retrieval.sparse_retriever import load_sparse_retriever
from app.retrieval.hybrid_retriever import hybrid_search
from app.reranker.llm_reranker import rerank_documents


dense = load_dense_retriever()
sparse = load_sparse_retriever()

query = "What is the document about?"

retrieved_docs = hybrid_search(query, dense, sparse)

reranked = rerank_documents(query, retrieved_docs)

print("\nTop Reranked Results:\n")

for i, doc in enumerate(reranked):
    print(f"\nResult {i+1}\n")
    print(doc[:400])