from sentence_transformers import SentenceTransformer
from text_splitter import split_text
from document_loader import load_document

model = SentenceTransformer("all-MiniLM-L6-v2")

text = load_document()
chunks = split_text(text)

embeddings = model.encode(chunks)

print("Number of chunks:", len(chunks))
print("Embedding size:", len(embeddings[0]))