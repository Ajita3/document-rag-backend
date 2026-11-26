
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.rag import generate_answer

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    session_id: str


@router.post("/ask")
def chat(request: ChatRequest):
    try:
        return generate_answer(
            question=request.question,
            session_id=request.session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
