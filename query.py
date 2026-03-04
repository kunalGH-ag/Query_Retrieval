from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load the same embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("index/faiss.index")

# Load document chunks
with open("index/chunks.txt", "r") as f:
    chunks = f.readlines()

def search(question, top_k=2):
    # Convert question to vector
    question_vector = model.encode([question])

    # Search in FAISS
    distances, indices = index.search(np.array(question_vector), top_k)

    # Fetch relevant text chunks
    results = []
    for idx in indices[0]:
        results.append(chunks[idx].strip())

    return results