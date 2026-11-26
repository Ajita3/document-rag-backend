
from app.services.embedding import generate_embeddings

texts = [
    "Students must attend at least 80% of classes.",
    "The attendance requirement is eighty percent."
]

embeddings = generate_embeddings(texts)

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First embedding:", embeddings[0][:5])
