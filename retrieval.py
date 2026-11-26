
from app.services.embedding import generate_embeddings
from app.services.vector_store import client, COLLECTION_NAME


def retrieve_chunks(
    question: str,
    limit: int = 5
) -> list[dict]:

    # Convert the user's question into an embedding
    question_embedding = generate_embeddings([question])[0]

    # Search Qdrant for similar document chunks
    result = client.query_points(
        collection_name=COLLECTION_NAME,
        query=question_embedding,
        limit=limit,
        with_payload=True
    )

    retrieved_chunks = []

    for point in result.points:
        retrieved_chunks.append({
            "text": point.payload.get("text", ""),
            "filename": point.payload.get("filename", ""),
            "chunk_index": point.payload.get("chunk_index", 0),
            "score": point.score
        })

    return retrieved_chunks
