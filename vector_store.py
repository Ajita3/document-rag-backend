import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
from uuid import uuid4

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "documents"
VECTOR_SIZE = 3072

if not QDRANT_URL or not QDRANT_API_KEY:
    raise ValueError("Qdrant URL or API key is missing from .env")

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)


def create_collection() -> None:
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        )
        print("Qdrant collection created successfully!")
    else:
        print("Qdrant collection already exists!")


def store_chunks(
    chunks: list[str],
    embeddings: list[list[float]],
    filename: str,
    document_id: str
) -> None:

    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings must match")

    points = []

    for index, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        points.append(
            models.PointStruct(
                id=str(uuid4()),
                vector=embedding,
                payload={
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": index,
                    "text": chunk
                }
            )
        )

    if points:
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )

    print(f"Successfully stored {len(points)} chunks in Qdrant!")