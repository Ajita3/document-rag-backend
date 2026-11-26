from app.services.vector_store import (
    create_collection,
    client,
    COLLECTION_NAME
)

try:
    create_collection()

    info = client.get_collection(COLLECTION_NAME)

    print("Connection successful!")
    print("Collection name:", COLLECTION_NAME)
    print("Vector size:", info.config.params.vectors.size)

except Exception as e:
    print("Qdrant connection failed:", e)