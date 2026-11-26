
from app.services.retrieval import retrieve_chunks


question = "What is the notice period mentioned in the offer letter?"

chunks = retrieve_chunks(question, limit=5)

print(f"Retrieved {len(chunks)} chunks")

for chunk in chunks:
    print("\n--------------------")
    print("Filename:", chunk["filename"])
    print("Chunk index:", chunk["chunk_index"])
    print("Score:", chunk["score"])
    print("Text:")
    print(chunk["text"])
