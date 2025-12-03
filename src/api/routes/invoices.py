"""
Invoice Automation API routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime
from src.core.database import get_db, Invoice
from src.invoice_automation.invoice_tracker import InvoiceTracker, InvoiceAnalytics

router = APIRouter()


class InvoiceCreate(BaseModel):
    business_id: int
    invoice_number: str
    client_name: str
    client_email: EmailStr
    amount: float
    currency: str = "USD"
    issue_date: datetime
    due_date: datetime
    description: Optional[str] = None
    payment_terms: Optional[str] = None


class InvoiceResponse(BaseModel):
    id: int
    invoice_number: str
    client_name: str
    client_email: str
    amount: float
    currency: str
    status: str
    issue_date: datetime
    due_date: datetime
    reminder_count: int

    class Config:
        from_attributes = True


class PaymentReminderResponse(BaseModel):
    invoice_id: int
    invoice_number: str
    message: str
    sent_at: datetime


@router.post("/", response_model=InvoiceResponse)
def create_invoice(invoice: InvoiceCreate, db: Session = Depends(get_db)):
    """Create a new invoice"""
    tracker = InvoiceTracker(db)

    # Check for duplicate invoice number
    existing = db.query(Invoice).filter(
        Invoice.invoice_number == invoice.invoice_number
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Invoice number already exists")

    new_invoice = tracker.create_invoice(**invoice.dict())
    return new_invoice


@router.get("/{invoice_id}", response_model=InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    """Get an invoice by ID"""
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    return invoice


@router.get("/", response_model=List[InvoiceResponse])
def list_invoices(
    business_id: Optional[int] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List invoices with optional filters"""
    query = db.query(Invoice)

    if business_id:
        query = query.filter(Invoice.business_id == business_id)

    if status:
        query = query.filter(Invoice.status == status)

    invoices = query.offset(skip).limit(limit).all()
    return invoices


@router.post("/{invoice_id}/mark-paid", response_model=InvoiceResponse)
def mark_invoice_paid(invoice_id: int, db: Session = Depends(get_db)):
    """Mark an invoice as paid"""
    tracker = InvoiceTracker(db)
    invoice = tracker.mark_as_paid(invoice_id)

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    return invoice


@router.post("/{invoice_id}/send-reminder", response_model=PaymentReminderResponse)
async def send_payment_reminder(invoice_id: int, db: Session = Depends(get_db)):
    """Manually send a payment reminder for an invoice"""
    tracker = InvoiceTracker(db)

    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    if invoice.status == "paid":
        raise HTTPException(status_code=400, detail="Invoice is already paid")

    try:
        follow_up = await tracker.send_payment_reminder(invoice)

        return PaymentReminderResponse(
            invoice_id=invoice.id,
            invoice_number=invoice.invoice_number,
            message=follow_up.message_sent,
            sent_at=follow_up.sent_at
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error sending reminder: {str(e)}")


@router.post("/process-reminders")
async def process_all_reminders(db: Session = Depends(get_db)):
    """Process all pending reminders (typically run as scheduled task)"""
    tracker = InvoiceTracker(db)

    try:
        results = await tracker.process_pending_reminders()
        return results

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing reminders: {str(e)}")


@router.get("/analytics/{business_id}", response_model=Dict[str, Any])
def get_invoice_analytics(business_id: int, days: int = 30, db: Session = Depends(get_db)):
    """Get cash flow and invoice analytics for a business"""
    analytics = InvoiceAnalytics(db)
    insights = analytics.get_cash_flow_insights(business_id, days)

    return insights


@router.get("/overdue/list", response_model=List[InvoiceResponse])
def get_overdue_invoices(db: Session = Depends(get_db)):
    """Get all overdue invoices"""
    tracker = InvoiceTracker(db)
    overdue = tracker.get_overdue_invoices()

    return overdue
