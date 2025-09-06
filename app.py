import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from typing import Optional, List
from datetime import datetime
import uuid
import csv

# Load environment variables from .env
load_dotenv()

# --- FastAPI instance ---
app = FastAPI(title="Support Assistant API")

# --- CORS setup ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace "*" with frontend URL(s) in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- in-memory fake DB ---
emails = {}

# --- Email model ---
class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str
    received_at: datetime
    sentiment: str = "neutral"
    priority: str = "not_urgent"
    draft: Optional[str] = None
    status: str = "pending"

# --- seed emails from CSV ---
@app.post("/seed")
def seed_emails():
    csv_file = Path(__file__).parent / "sample_emails.csv"
    if not csv_file.exists():
        raise HTTPException(status_code=500, detail="CSV file not found")

    emails.clear()
    try:
        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                eid = str(uuid.uuid4())
                body_lower = row.get("body", "").lower()
                priority = "urgent" if any(k in body_lower for k in ["urgent", "immediately", "critical", "cannot", "blocked", "down"]) else "not_urgent"
                sentiment = "negative" if any(k in body_lower for k in ["cannot", "error", "issue", "fail", "down"]) else "neutral"
                emails[eid] = Email(
                    id=eid,
                    sender=row.get("sender", "unknown"),
                    subject=row.get("subject", ""),
                    body=row.get("body", ""),
                    received_at=datetime.strptime(row.get("sent_date", "1970-01-01 00:00:00"), "%Y-%m-%d %H:%M:%S"),
                    sentiment=sentiment,
                    priority=priority,
                )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading CSV: {e}")
    return {"message": "seeded", "count": len(emails)}

# --- list emails ---
@app.get("/emails", response_model=List[Email])
def list_emails():
    return list(emails.values())

# --- draft email ---
@app.post("/emails/{email_id}/draft")
def draft_email(email_id: str, draft_content: Optional[str] = None):
    if email_id not in emails:
        raise HTTPException(status_code=404, detail="Email not found")
    email = emails[email_id]
    email.status = "drafted"
    if draft_content is not None:
        email.draft = draft_content
    emails[email_id] = email
    return {"message": "Email drafted", "email": email}

# --- send email (no draft needed) ---
@app.post("/emails/{email_id}/send")
def send_email(email_id: str):
    if email_id not in emails:
        raise HTTPException(status_code=404, detail="Email not found")
    e = emails[email_id]
    # Skip draft check, allow direct sending
    e.status = "sent"
    emails[email_id] = e  # update storage
    return {"message": "sent", "email": e}

# --- stats ---
@app.get("/stats")
def stats():
    total = len(emails)
    pending = sum(1 for e in emails.values() if e.status == "pending")
    drafted = sum(1 for e in emails.values() if e.status == "drafted")
    sent = sum(1 for e in emails.values() if e.status == "sent")
    urgent = sum(1 for e in emails.values() if e.priority == "urgent")
    return {
        "total": total,
        "pending": pending,
        "drafted": drafted,
        "sent": sent,
        "urgent": urgent,
    }

# --- root ---
@app.get("/")
def root():
    return {"message": "Support Assistant API is running!"}
