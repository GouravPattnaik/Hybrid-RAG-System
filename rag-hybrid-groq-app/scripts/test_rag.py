import sys
import os

# Add the rag-hybrid-groq-app directory to the Python path
directory_path = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(directory_path, ".."))
sys.path.insert(0, project_root)

from app.generation.rag_pipeline import RAGPipeline


rag = RAGPipeline()

query = "What is the main topic of the document?"

answer, docs = rag.run(query)

print("\nANSWER:\n")
print(answer)

print("\nSOURCE CHUNKS:\n")

for i, doc in enumerate(docs):
    print(f"\nChunk {i+1}")
    print(doc[:400])