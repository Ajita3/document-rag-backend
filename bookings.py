
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database.database import SessionLocal
from app.services.booking import extract_booking_details, save_booking

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class BookingRequest(BaseModel):
    message: str


@router.post("/extract-and-save")
def create_booking(request: BookingRequest, db: Session = Depends(get_db)):
    details = extract_booking_details(request.message)

    try:
        result = save_booking(db, details)
        return {
            "extracted_details": details,
            **result
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
