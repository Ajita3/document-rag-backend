
from fastapi import FastAPI

from app.api.documents import router as documents_router

from app.database.database import Base, engine
from app.database import models
from app.api.chat import router as chat_router

from app.api.bookings import router as bookings_router

app = FastAPI(
    title="Document RAG Backend",
    description="Document ingestion and conversational RAG API",
    version="1.0.0"
)


Base.metadata.create_all(bind=engine)


app.include_router(chat_router, prefix="/api/v1/chat", tags=["Chat"])

app.include_router(
    bookings_router,
    prefix="/api/v1/bookings",
    tags=["Bookings"]
)

@app.get("/")
def home():
    return {
        "message": "Document RAG Backend is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
