from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Read the document
with open("data/documents.txt", "r") as file:
    text = file.read()

# 3. Split text into chunks (paragraphs)
chunks = [chunk.strip() for chunk in text.split("\n") if chunk.strip()]

# 4. Convert chunks into vectors
embeddings = model.encode(chunks)

# 5. Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# 6. Save FAISS index to disk
faiss.write_index(index, "index/faiss.index")

# 7. Save chunks for later retrieval
with open("index/chunks.txt", "w") as f:
    for chunk in chunks:
        f.write(chunk + "\n")

print("Document ingestion completed successfully.")