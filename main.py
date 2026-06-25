from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Ticket Classifier API",
    version="1.0.0"
)


# Request Model
class TicketRequest(BaseModel):
    ticket_id: str
    channel: Optional[str] = None
    locale: Optional[str] = None
    message: str


# Root Route
@app.get("/")
def home():
    return {
        "message": "Ticket Classifier API is running."
    }


# Health Route
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Ticket Classification Route
@app.post("/sort-ticket")
def sort_ticket(ticket: TicketRequest):

    message = ticket.message.lower()

    # Phishing
    if (
        "otp" in message
        or "pin" in message
        or "password" in message
        or "scam" in message
        or "fraud" in message
    ):
        return {
            "ticket_id": ticket.ticket_id,
            "case_type": "phishing_or_social_engineering",
            "severity": "critical",
            "department": "fraud_risk",
            "agent_summary":
                "Customer reports a suspicious request for account information.",
            "human_review_required": True,
            "confidence": 0.95
        }

    # Wrong Transfer
    elif (
        "wrong number" in message
        or "wrong recipient" in message
        or "sent to wrong" in message
    ):
        return {
            "ticket_id": ticket.ticket_id,
            "case_type": "wrong_transfer",
            "severity": "high",
            "department": "dispute_resolution",
            "agent_summary":
                "Customer reports sending money to the wrong recipient.",
            "human_review_required": True,
            "confidence": 0.90
        }

    # Payment Failed
    elif (
        "payment failed" in message
        or "transaction failed" in message
        or "balance deducted" in message
        or "money deducted" in message
    ):
        return {
            "ticket_id": ticket.ticket_id,
            "case_type": "payment_failed",
            "severity": "high",
            "department": "payments_ops",
            "agent_summary":
                "Customer reports a failed transaction with balance deduction.",
            "human_review_required": False,
            "confidence": 0.88
        }

    # Refund
    elif (
        "refund" in message
        or "money back" in message
    ):
        return {
            "ticket_id": ticket.ticket_id,
            "case_type": "refund_request",
            "severity": "low",
            "department": "customer_support",
            "agent_summary":
                "Customer requests a refund for a previous transaction.",
            "human_review_required": False,
            "confidence": 0.85
        }

    # Other
    else:
        return {
            "ticket_id": ticket.ticket_id,
            "case_type": "other",
            "severity": "low",
            "department": "customer_support",
            "agent_summary":
                "Customer reported a general issue requiring support assistance.",
            "human_review_required": False,
            "confidence": 0.60
        }