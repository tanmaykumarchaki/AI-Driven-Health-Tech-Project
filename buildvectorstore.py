from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

# Sample medical knowledge (replace with real data)
documents = [
    "Paracetamol is used to reduce fever and relieve pain.",
    "Ibuprofen is a nonsteroidal anti-inflammatory drug.",
    "Amoxicillin is an antibiotic used for bacterial infections.",
    "Cetirizine is used for allergies.",
    "Metformin is used for type 2 diabetes."
]

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
embeddings = model.encode(documents).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Create folder
os.makedirs("vectorstore", exist_ok=True)

# Save index + docs
faiss.write_index(index, "vectorstore/index.faiss")
np.save("vectorstore/docs.npy", documents)

print("✅ Vectorstore created successfully")