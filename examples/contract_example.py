"""
Example: AI-powered contract analysis and negotiation
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.database import SessionLocal, Business
from src.contract_negotiation.negotiator import ContractNegotiator, BetaTester


# Sample contract text
SAMPLE_CONTRACT = """SERVICE AGREEMENT

This Service Agreement ("Agreement") is entered into as of December 1, 2025, by and between:

Freelance Pro LLC ("Service Provider")
and
Tech Innovations Inc. ("Client")

1. SCOPE OF WORK
The Service Provider agrees to develop a custom web application according to the specifications provided by the Client.

2. PAYMENT TERMS
The Client agrees to pay a total of $15,000 upon project completion.
Payment shall be made within 30 days of invoice.

3. TIMELINE
Project completion is estimated at 3 months from the start date.

4. INTELLECTUAL PROPERTY
All work product shall become the property of the Client upon full payment.

5. LIABILITY
The Service Provider's liability shall not exceed the total contract value.

6. TERMINATION
Either party may terminate this agreement with 30 days written notice.
Upon termination, Client shall pay for work completed to date.

7. CONFIDENTIALITY
Both parties agree to maintain confidentiality of proprietary information.

8. DISPUTE RESOLUTION
Disputes shall be resolved through arbitration in accordance with AAA rules.
"""


async def main():
    """Example contract negotiation usage"""
    db = SessionLocal()

    try:
        print("="*60)
        print("AI Contract Negotiation Example")
        print("="*60)

        # Get or create a business
        business = db.query(Business).first()
        if not business:
            print("\nCreating sample business...")
            business = Business(
                name="Freelance Pro LLC",
                email="legal@freelancepro.com",
                industry="Software Development"
            )
            db.add(business)
            db.commit()
            db.refresh(business)
            print(f"✓ Created business: {business.name}")

        # Create contract negotiator
        negotiator = ContractNegotiator(db)

        # Create and analyze contract
        print("\nAnalyzing contract with AI...")
        contract = await negotiator.create_contract_analysis(
            business_id=business.id,
            title="Web Development Service Agreement",
            contract_type="service_agreement",
            content=SAMPLE_CONTRACT,
            parties=["Freelance Pro LLC", "Tech Innovations Inc."]
        )

        print(f"✓ Contract created: {contract.title}")
        print(f"  Status: {contract.status}")
        print(f"  Risk Score: {contract.risk_score:.2f}/1.0")

        print("\n" + "-"*60)
        print("AI Analysis Summary:")
        print("-"*60)
        print(contract.analysis_summary)
        print("-"*60)

        # Simulate negotiation round 1
        print("\n\nNegotiation Round 1:")
        print("-"*60)
        print("Client proposes:")
        client_proposal = """We would like to propose the following changes:
1. Payment in 3 installments: 30% upfront, 40% at midpoint, 30% on completion
2. Extend timeline to 4 months to ensure quality
3. Add a clause for ongoing support for 3 months post-launch"""

        print(client_proposal)

        negotiation1 = await negotiator.process_negotiation_round(
            contract_id=contract.id,
            party="Tech Innovations Inc.",
            proposal=client_proposal,
            negotiation_goals=[
                "Maintain healthy cash flow",
                "Ensure reasonable timeline",
                "Clarify support scope and compensation"
            ]
        )

        print("\nAI Analysis:")
        print(negotiation1.ai_analysis)
        print("\nAI Response:")
        print(negotiation1.ai_response)
        print("-"*60)

        # Simulate negotiation round 2
        print("\n\nNegotiation Round 2:")
        print("-"*60)
        print("Service Provider counter-proposes:")
        counter_proposal = """Thank you for your proposal. We agree to:
1. Payment in installments: 40% upfront, 30% at midpoint, 30% on completion
2. Timeline of 3.5 months
3. Post-launch support limited to bug fixes for 2 months, additional features billed separately"""

        negotiation2 = await negotiator.process_negotiation_round(
            contract_id=contract.id,
            party="Freelance Pro LLC",
            proposal=counter_proposal
        )

        print("\nAI Analysis:")
        print(negotiation2.ai_analysis)
        print("-"*60)

        # Accept the terms
        print("\nClient accepts the counter-proposal...")
        negotiator.accept_proposal(negotiation2.id)
        print("✓ Proposal accepted - Contract finalized")

        # Get beta testing metrics
        print("\nBeta Testing Metrics:")
        print("-"*60)
        tester = BetaTester(db)
        metrics = tester.get_negotiation_metrics(contract.id)

        print(f"Total Negotiation Rounds: {metrics['total_rounds']}")
        print(f"Contract Status: {metrics['status']}")
        print(f"Final Risk Score: {metrics['risk_score']:.2f}")
        print(f"Negotiation Duration: {metrics['duration_days']} days")
        print(f"Accepted Proposals: {metrics['accepted_proposals']}")
        print(f"Rejected Proposals: {metrics['rejected_proposals']}")
        print("-"*60)

        print("\n" + "="*60)
        print("✓ Contract negotiation example complete!")
        print("="*60)

    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
