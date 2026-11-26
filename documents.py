
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from pypdf import PdfReader
from io import BytesIO
from uuid import uuid4

from app.services.chunking import chunk_text
from app.services.embedding import generate_embeddings
from app.services.vector_store import store_chunks

from app.database.database import SessionLocal
from app.database.models import Document


router = APIRouter()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    strategy: str = Form("recursive")
):
    # Validate filename
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided"
        )

    filename = file.filename.lower()

    # Validate file type
    if not filename.endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    # Validate chunking strategy
    if strategy not in ["fixed", "recursive"]:
        raise HTTPException(
            status_code=400,
            detail="Strategy must be fixed or recursive"
        )

    content = await file.read()

    # Extract text from TXT files
    if filename.endswith(".txt"):
        text = content.decode("utf-8", errors="ignore")

    # Extract text from PDF files
    else:
        try:
            pdf_file = BytesIO(content)
            reader = PdfReader(pdf_file)

            text = ""

            for page in reader.pages:
                extracted_text = page.extract_text()

                if extracted_text:
                    text += extracted_text + "\n"

        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Could not read the PDF file"
            )

    # Check extracted text
    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in the document"
        )

    # Split text into chunks
    chunks = chunk_text(
        text=text,
        strategy=strategy,
        chunk_size=500,
        overlap=100
    )

    # Generate a unique document ID
    document_id = str(uuid4())

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store chunks and embeddings in Qdrant
    try:
        store_chunks(
            chunks=chunks,
            embeddings=embeddings,
            filename=file.filename,
            document_id=document_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to store document in Qdrant: {str(e)}"
        )

    # Save document metadata in SQLite
    db = SessionLocal()

    try:
        document = Document(
            document_id=document_id,
            filename=file.filename,
            file_type="pdf" if filename.endswith(".pdf") else "txt",
            strategy=strategy,
            character_count=len(text),
            chunk_count=len(chunks)
        )

        db.add(document)
        db.commit()

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Failed to save document metadata: {str(e)}"
        )

    finally:
        db.close()

    # Return processing information
    return {
        "message": "Document uploaded and processed successfully",
        "document_id": document_id,
        "filename": file.filename,
        "strategy": strategy,
        "character_count": len(text),
        "chunk_count": len(chunks),
        "embedding_dimensions": len(embeddings[0]) if embeddings else 0
    }
