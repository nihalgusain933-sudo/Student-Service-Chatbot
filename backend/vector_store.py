import pickle
from pathlib import Path
from sentence_transformers import SentenceTransformer
from text_splitter import split_text
from document_loader import load_document

model = SentenceTransformer("all-MiniLM-L6-v2")

text = load_document()
chunks = split_text(text)
embeddings = model.encode(chunks)

data = {
    "chunks": chunks,
    "embeddings": embeddings
}

file_path = Path(__file__).parent.parent / "data" / "vector_store.pkl"

with open(file_path, "wb") as file:
    pickle.dump(data, file)

print("Vector store created successfully")
print("Number of chunks:", len(chunks))