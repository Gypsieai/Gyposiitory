"""
Example: Invoice tracking and automated payment reminders
"""

import asyncio
import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.database import SessionLocal, Business
from src.invoice_automation.invoice_tracker import InvoiceTracker, InvoiceAnalytics


async def main():
    """Example invoice automation usage"""
    db = SessionLocal()

    try:
        print("="*60)
        print("Invoice Automation Example")
        print("="*60)

        # Get or create a business
        business = db.query(Business).first()
        if not business:
            print("\nCreating sample business...")
            business = Business(
                name="Freelance Pro LLC",
                email="billing@freelancepro.com",
                industry="Consulting"
            )
            db.add(business)
            db.commit()
            db.refresh(business)
            print(f"✓ Created business: {business.name}")

        # Create invoice tracker
        tracker = InvoiceTracker(db)

        # Create sample invoices
        print("\nCreating sample invoices...")

        invoice1 = tracker.create_invoice(
            business_id=business.id,
            invoice_number="INV-2025-001",
            client_name="Tech Startup Inc",
            client_email="billing@techstartup.com",
            amount=5000.00,
            issue_date=datetime.utcnow() - timedelta(days=20),
            due_date=datetime.utcnow() + timedelta(days=10),
            description="Website development and design services",
            payment_terms="Net 30"
        )
        print(f"✓ Created invoice: {invoice1.invoice_number}")

        invoice2 = tracker.create_invoice(
            business_id=business.id,
            invoice_number="INV-2025-002",
            client_name="Marketing Agency Co",
            client_email="accounts@marketingco.com",
            amount=2500.00,
            issue_date=datetime.utcnow() - timedelta(days=35),
            due_date=datetime.utcnow() - timedelta(days=5),  # Overdue
            description="SEO consulting services",
            payment_terms="Net 30"
        )
        print(f"✓ Created invoice: {invoice2.invoice_number}")

        # Generate and send payment reminder
        print(f"\nGenerating AI payment reminder for {invoice2.invoice_number}...")
        reminder_message = await tracker.generate_payment_reminder(
            invoice=invoice2,
            reminder_type="reminder"
        )
        print("\n" + "-"*60)
        print("AI-Generated Payment Reminder:")
        print("-"*60)
        print(reminder_message)
        print("-"*60)

        # Send the reminder
        print(f"\nSending payment reminder...")
        follow_up = await tracker.send_payment_reminder(invoice2)
        print(f"✓ Reminder sent via {follow_up.channel}")

        # Get analytics
        print("\nGenerating cash flow analytics...")
        analytics = InvoiceAnalytics(db)
        insights = analytics.get_cash_flow_insights(business.id, days=60)

        print("\n" + "="*60)
        print("Cash Flow Insights (Last 60 Days)")
        print("="*60)
        print(f"Total Invoiced: ${insights['total_invoiced']:,.2f}")
        print(f"Total Paid: ${insights['total_paid']:,.2f}")
        print(f"Total Pending: ${insights['total_pending']:,.2f}")
        print(f"Total Overdue: ${insights['total_overdue']:,.2f}")
        print(f"Collection Rate: {insights['collection_rate']:.1f}%")
        print(f"Average Payment Time: {insights['average_payment_time_days']:.1f} days")
        print(f"Invoice Count: {insights['invoice_count']}")
        print("="*60)

        # Mark an invoice as paid
        print(f"\nMarking {invoice1.invoice_number} as paid...")
        tracker.mark_as_paid(invoice1.id)
        print("✓ Invoice marked as paid")

        print("\n" + "="*60)
        print("✓ Invoice automation example complete!")
        print("="*60)

    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
