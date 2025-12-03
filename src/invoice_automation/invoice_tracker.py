"""
Invoice Tracking and Payment Follow-Up Automation
Automatically tracks invoices and sends intelligent payment reminders
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import logging
from sqlalchemy.orm import Session
from src.core.database import Invoice, InvoiceFollowUp, Business
from src.core.ai_provider import get_ai_provider
from src.core.config import settings

logger = logging.getLogger(__name__)


class InvoiceTracker:
    """
    Tracks invoices and manages automated payment follow-ups
    """

    def __init__(self, db: Session):
        self.db = db
        self.ai_provider = get_ai_provider()

    def create_invoice(
        self,
        business_id: int,
        invoice_number: str,
        client_name: str,
        client_email: str,
        amount: float,
        issue_date: datetime,
        due_date: datetime,
        description: Optional[str] = None,
        payment_terms: Optional[str] = None,
        currency: str = "USD"
    ) -> Invoice:
        """Create a new invoice"""
        invoice = Invoice(
            business_id=business_id,
            invoice_number=invoice_number,
            client_name=client_name,
            client_email=client_email,
            amount=amount,
            currency=currency,
            issue_date=issue_date,
            due_date=due_date,
            description=description,
            payment_terms=payment_terms,
            status="pending"
        )
        self.db.add(invoice)
        self.db.commit()
        self.db.refresh(invoice)

        logger.info(f"Created invoice {invoice_number} for ${amount}")
        return invoice

    def mark_as_paid(self, invoice_id: int, paid_at: Optional[datetime] = None) -> Invoice:
        """Mark an invoice as paid"""
        invoice = self.db.query(Invoice).filter(Invoice.id == invoice_id).first()
        if invoice:
            invoice.status = "paid"
            invoice.paid_at = paid_at or datetime.utcnow()
            invoice.updated_at = datetime.utcnow()
            self.db.commit()
            self.db.refresh(invoice)
            logger.info(f"Marked invoice {invoice.invoice_number} as paid")

        return invoice

    def get_overdue_invoices(self) -> List[Invoice]:
        """Get all overdue unpaid invoices"""
        now = datetime.utcnow()
        return self.db.query(Invoice).filter(
            Invoice.status == "pending",
            Invoice.due_date < now
        ).all()

    def get_upcoming_due_invoices(self, days_ahead: int = 7) -> List[Invoice]:
        """Get invoices due within specified days"""
        now = datetime.utcnow()
        future_date = now + timedelta(days=days_ahead)

        return self.db.query(Invoice).filter(
            Invoice.status == "pending",
            Invoice.due_date >= now,
            Invoice.due_date <= future_date
        ).all()

    def should_send_reminder(self, invoice: Invoice) -> bool:
        """Determine if a reminder should be sent for an invoice"""
        now = datetime.utcnow()
        days_since_issue = (now - invoice.issue_date).days

        # Check if it's time for a reminder based on configured days
        reminder_days = settings.get_payment_reminder_days()

        for reminder_day in reminder_days:
            if days_since_issue >= reminder_day:
                # Check if we've already sent a reminder recently
                if invoice.last_reminder_sent:
                    days_since_reminder = (now - invoice.last_reminder_sent).days
                    if days_since_reminder < 7:  # Don't spam - wait at least 7 days
                        return False
                return True

        return False

    async def generate_payment_reminder(
        self,
        invoice: Invoice,
        reminder_type: str = "reminder"
    ) -> str:
        """
        Generate a personalized payment reminder message using AI

        Args:
            invoice: The invoice to generate reminder for
            reminder_type: Type of reminder (reminder, escalation, custom)

        Returns:
            Personalized reminder message
        """
        now = datetime.utcnow()
        days_overdue = (now - invoice.due_date).days if invoice.due_date < now else 0
        days_until_due = (invoice.due_date - now).days if invoice.due_date > now else 0

        # Build context for AI
        context = f"""Generate a professional payment reminder email for the following invoice:

Invoice Details:
- Invoice Number: {invoice.invoice_number}
- Client Name: {invoice.client_name}
- Amount: ${invoice.amount} {invoice.currency}
- Issue Date: {invoice.issue_date.strftime('%Y-%m-%d')}
- Due Date: {invoice.due_date.strftime('%Y-%m-%d')}
- Description: {invoice.description or 'N/A'}
- Payment Terms: {invoice.payment_terms or 'N/A'}

Status:
- Days Overdue: {days_overdue if days_overdue > 0 else 0}
- Days Until Due: {days_until_due if days_until_due > 0 else 0}
- Reminder Count: {invoice.reminder_count}
- Previous Reminders: {'Yes' if invoice.last_reminder_sent else 'No'}

Reminder Type: {reminder_type}
"""

        if reminder_type == "escalation":
            context += "\nThis is an escalation email - the payment is significantly overdue. Be firm but professional."
        elif days_overdue > 0:
            context += f"\nThe payment is {days_overdue} days overdue. Be polite but firm."
        else:
            context += "\nThis is a friendly reminder before the due date. Keep it warm and professional."

        context += """

Please generate:
1. Subject line
2. Email body

The tone should be professional, understanding, but clear about the need for payment.
Include:
- A brief reminder of the service/work completed
- Clear payment amount and due date
- Payment instructions
- A professional closing

Format as:
Subject: [subject line]

[email body]
"""

        messages = [
            {"role": "system", "content": "You are a professional business communication assistant specializing in payment follow-ups."},
            {"role": "user", "content": context}
        ]

        try:
            reminder_message = await self.ai_provider.generate_completion(
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            return reminder_message
        except Exception as e:
            logger.error(f"Error generating reminder: {e}")
            # Fallback to template
            return self._generate_template_reminder(invoice, days_overdue, days_until_due)

    def _generate_template_reminder(
        self,
        invoice: Invoice,
        days_overdue: int,
        days_until_due: int
    ) -> str:
        """Fallback template reminder"""
        if days_overdue > 0:
            subject = f"Payment Reminder: Invoice {invoice.invoice_number} - {days_overdue} days overdue"
            body = f"""Dear {invoice.client_name},

This is a friendly reminder that invoice {invoice.invoice_number} for ${invoice.amount} {invoice.currency} is now {days_overdue} days overdue.

Original Due Date: {invoice.due_date.strftime('%B %d, %Y')}
Amount Due: ${invoice.amount} {invoice.currency}

We understand that oversights happen. If you have already processed this payment, please disregard this reminder.

If you have any questions or concerns about this invoice, please don't hesitate to reach out.

Thank you for your prompt attention to this matter.

Best regards"""
        else:
            subject = f"Payment Reminder: Invoice {invoice.invoice_number} due in {days_until_due} days"
            body = f"""Dear {invoice.client_name},

This is a friendly reminder that invoice {invoice.invoice_number} for ${invoice.amount} {invoice.currency} is due on {invoice.due_date.strftime('%B %d, %Y')}.

Amount Due: ${invoice.amount} {invoice.currency}
Due Date: {invoice.due_date.strftime('%B %d, %Y')}

Thank you for your business!

Best regards"""

        return f"Subject: {subject}\n\n{body}"

    async def send_payment_reminder(
        self,
        invoice: Invoice,
        channel: str = "email"
    ) -> InvoiceFollowUp:
        """
        Send a payment reminder for an invoice

        Args:
            invoice: The invoice to send reminder for
            channel: Communication channel (email, sms, slack)

        Returns:
            InvoiceFollowUp record
        """
        # Determine reminder type
        now = datetime.utcnow()
        days_overdue = (now - invoice.due_date).days

        if days_overdue > settings.OVERDUE_ESCALATION_DAYS:
            reminder_type = "escalation"
        else:
            reminder_type = "reminder"

        # Generate personalized message
        message = await self.generate_payment_reminder(invoice, reminder_type)

        # TODO: Actually send via email/SMS/Slack
        # For now, we'll just log and record it
        logger.info(f"Sending {reminder_type} for invoice {invoice.invoice_number} via {channel}")
        logger.debug(f"Message: {message}")

        # Record the follow-up
        follow_up = InvoiceFollowUp(
            invoice_id=invoice.id,
            follow_up_type=reminder_type,
            message_sent=message,
            channel=channel,
            sent_at=datetime.utcnow()
        )
        self.db.add(follow_up)

        # Update invoice
        invoice.last_reminder_sent = datetime.utcnow()
        invoice.reminder_count += 1

        if days_overdue > 0:
            invoice.status = "overdue"

        self.db.commit()
        self.db.refresh(follow_up)

        return follow_up

    async def process_pending_reminders(self) -> Dict[str, Any]:
        """
        Process all invoices and send reminders as needed
        This would typically be run as a scheduled task
        """
        results = {
            "invoices_checked": 0,
            "reminders_sent": 0,
            "errors": []
        }

        # Get all pending and overdue invoices
        pending_invoices = self.db.query(Invoice).filter(
            Invoice.status.in_(["pending", "overdue"])
        ).all()

        results["invoices_checked"] = len(pending_invoices)

        for invoice in pending_invoices:
            try:
                if self.should_send_reminder(invoice):
                    await self.send_payment_reminder(invoice)
                    results["reminders_sent"] += 1
            except Exception as e:
                logger.error(f"Error processing invoice {invoice.invoice_number}: {e}")
                results["errors"].append({
                    "invoice_number": invoice.invoice_number,
                    "error": str(e)
                })

        logger.info(f"Reminder processing complete: {results}")
        return results


class InvoiceAnalytics:
    """Analytics for invoice and payment tracking"""

    def __init__(self, db: Session):
        self.db = db

    def get_cash_flow_insights(self, business_id: int, days: int = 30) -> Dict[str, Any]:
        """Get cash flow insights for a business"""
        now = datetime.utcnow()
        start_date = now - timedelta(days=days)

        invoices = self.db.query(Invoice).filter(
            Invoice.business_id == business_id,
            Invoice.created_at >= start_date
        ).all()

        total_invoiced = sum(inv.amount for inv in invoices)
        total_paid = sum(inv.amount for inv in invoices if inv.status == "paid")
        total_pending = sum(inv.amount for inv in invoices if inv.status == "pending")
        total_overdue = sum(inv.amount for inv in invoices if inv.status == "overdue")

        avg_payment_time = self._calculate_avg_payment_time(invoices)

        return {
            "period_days": days,
            "total_invoiced": total_invoiced,
            "total_paid": total_paid,
            "total_pending": total_pending,
            "total_overdue": total_overdue,
            "collection_rate": (total_paid / total_invoiced * 100) if total_invoiced > 0 else 0,
            "average_payment_time_days": avg_payment_time,
            "invoice_count": len(invoices)
        }

    def _calculate_avg_payment_time(self, invoices: List[Invoice]) -> float:
        """Calculate average time to payment"""
        paid_invoices = [inv for inv in invoices if inv.status == "paid" and inv.paid_at]

        if not paid_invoices:
            return 0.0

        total_days = sum(
            (inv.paid_at - inv.issue_date).days
            for inv in paid_invoices
        )

        return total_days / len(paid_invoices)
