from app.retrieval.dense_retriever import load_dense_retriever
from app.retrieval.sparse_retriever import load_sparse_retriever
from app.retrieval.hybrid_retriever import hybrid_search
from app.reranker.llm_reranker import rerank_documents
from app.generation.response_generator import stream_answer


class RAGPipeline:

    def __init__(self):

        self.dense = load_dense_retriever()
        self.sparse = load_sparse_retriever()

    def stream(self, query):

        retrieved_docs = hybrid_search(query, self.dense, self.sparse)

        top_docs = rerank_documents(query, retrieved_docs)

        return stream_answer(query, top_docs), top_docs