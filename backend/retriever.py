import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

file_path = Path(__file__).parent.parent / "data" / "vector_store.pkl"

with open(file_path, "rb") as file:
    data = pickle.load(file)

chunks = data["chunks"]
embeddings = np.array(data["embeddings"])


def search(query, top_k=3):
    query_embedding = model.encode([query])[0]

    similarities = np.dot(embeddings, query_embedding) / (
        np.linalg.norm(embeddings, axis=1) *
        np.linalg.norm(query_embedding)
    )

    best_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append(chunks[index])

    return results
