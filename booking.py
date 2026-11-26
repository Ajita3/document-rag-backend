
import re
from datetime import datetime
from sqlalchemy.orm import Session
from app.database.models import Booking


def extract_booking_details(text: str):
    email_match = re.search(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        text
    )

    date_match = re.search(
        r'\b\d{4}-\d{2}-\d{2}\b',
        text
    )

    time_match = re.search(
        r'\b\d{1,2}:\d{2}\s*(?:AM|PM)?\b',
        text,
        re.IGNORECASE
    )

    name_match = re.search(
        r'\bmy name is\s+([A-Za-z ]+)',
        text,
        re.IGNORECASE
    )

    return {
        "name": name_match.group(1).strip() if name_match else None,
        "email": email_match.group(0) if email_match else None,
        "date": date_match.group(0) if date_match else None,
        "time": time_match.group(0) if time_match else None
    }


def save_booking(db: Session, details: dict):
    if not all(details.values()):
        return {"saved": False, "details": details}

    booking = Booking(
        name=details["name"],
        email=details["email"],
        interview_date=details["date"],
        interview_time=details["time"]
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {"saved": True, "booking_id": booking.id}
