"""
Autonomous AI Contract Negotiation Agent
Analyzes contracts, identifies risks, and provides negotiation suggestions
"""

from typing import List, Dict, Optional, Any, Tuple
from datetime import datetime
import logging
import re
from sqlalchemy.orm import Session
from src.core.database import Contract, ContractClause, Negotiation, Business
from src.core.ai_provider import get_ai_provider
from src.core.config import settings

logger = logging.getLogger(__name__)


class ContractAnalyzer:
    """
    Analyzes contracts for risks, issues, and opportunities
    """

    def __init__(self):
        self.ai_provider = get_ai_provider()

    async def analyze_contract(
        self,
        contract_content: str,
        contract_type: Optional[str] = None,
        analysis_depth: str = "comprehensive"
    ) -> Dict[str, Any]:
        """
        Perform comprehensive contract analysis

        Args:
            contract_content: The full contract text
            contract_type: Type of contract (service_agreement, nda, employment, etc.)
            analysis_depth: Level of analysis (quick, standard, comprehensive)

        Returns:
            Analysis results including risk score, summary, and identified clauses
        """
        logger.info(f"Analyzing contract with {analysis_depth} depth")

        # Build analysis prompt based on depth
        if analysis_depth == "quick":
            max_tokens = 500
            instructions = "Provide a brief summary and identify major risks."
        elif analysis_depth == "comprehensive":
            max_tokens = 2000
            instructions = "Provide a detailed analysis including all risks, obligations, rights, and recommendations."
        else:  # standard
            max_tokens = 1000
            instructions = "Provide a balanced analysis covering key risks and important clauses."

        prompt = f"""Analyze the following contract:

Contract Type: {contract_type or 'General'}

CONTRACT TEXT:
{contract_content}

{instructions}

Please provide:
1. Overall Risk Assessment (Low/Medium/High) with explanation
2. Key Concerns and Red Flags
3. Important Clauses to Review
4. Favorable Terms
5. Missing or Unclear Provisions
6. Recommendations for Negotiation

Format your response as structured JSON with these sections.
"""

        messages = [
            {
                "role": "system",
                "content": "You are an expert contract attorney with decades of experience in contract law, negotiation, and risk assessment."
            },
            {"role": "user", "content": prompt}
        ]

        try:
            analysis_text = await self.ai_provider.generate_completion(
                messages=messages,
                temperature=0.3,  # Lower temperature for more consistent analysis
                max_tokens=max_tokens
            )

            # Parse the analysis
            analysis = self._parse_analysis(analysis_text, contract_content)

            logger.info(f"Contract analysis complete - Risk Level: {analysis.get('risk_level', 'Unknown')}")
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing contract: {e}")
            raise

    def _parse_analysis(self, analysis_text: str, contract_content: str) -> Dict[str, Any]:
        """Parse AI analysis into structured format"""
        # Try to extract risk level
        risk_level = "Medium"  # Default
        risk_score = 0.5

        if "high risk" in analysis_text.lower():
            risk_level = "High"
            risk_score = 0.8
        elif "low risk" in analysis_text.lower():
            risk_level = "Low"
            risk_score = 0.2

        return {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "analysis_summary": analysis_text,
            "analyzed_at": datetime.utcnow().isoformat(),
            "contract_length": len(contract_content),
            "word_count": len(contract_content.split())
        }

    async def identify_clauses(
        self,
        contract_content: str
    ) -> List[Dict[str, Any]]:
        """
        Identify and categorize individual clauses in a contract

        Returns:
            List of identified clauses with type, content, and risk assessment
        """
        prompt = f"""Analyze this contract and identify all major clauses:

{contract_content}

For each clause, provide:
1. Clause Type (e.g., Payment, Liability, Termination, Confidentiality, etc.)
2. Brief Content Summary
3. Risk Level (Low/Medium/High)
4. Potential Issues or Concerns

Format as a list of clauses.
"""

        messages = [
            {
                "role": "system",
                "content": "You are a contract expert specializing in clause analysis and risk assessment."
            },
            {"role": "user", "content": prompt}
        ]

        try:
            response = await self.ai_provider.generate_completion(
                messages=messages,
                temperature=0.3,
                max_tokens=1500
            )

            # Parse clauses from response
            clauses = self._parse_clauses(response)
            return clauses

        except Exception as e:
            logger.error(f"Error identifying clauses: {e}")
            return []

    def _parse_clauses(self, response: str) -> List[Dict[str, Any]]:
        """Parse clause analysis from AI response"""
        # This is a simplified parser - in production, you'd want more sophisticated parsing
        clauses = []

        # Common clause types to look for
        clause_types = [
            "payment", "liability", "termination", "confidentiality",
            "intellectual property", "indemnification", "warranty",
            "dispute resolution", "force majeure", "assignment"
        ]

        for clause_type in clause_types:
            if clause_type.lower() in response.lower():
                # Extract relevant section
                clauses.append({
                    "clause_type": clause_type.title(),
                    "risk_level": "Medium",  # Default
                    "identified": True
                })

        return clauses


class ContractNegotiator:
    """
    Handles autonomous contract negotiation
    """

    def __init__(self, db: Session):
        self.db = db
        self.ai_provider = get_ai_provider()
        self.analyzer = ContractAnalyzer()

    async def create_contract_analysis(
        self,
        business_id: int,
        title: str,
        contract_type: str,
        content: str,
        parties: List[str]
    ) -> Contract:
        """Create a new contract and perform initial analysis"""
        # Perform analysis
        analysis = await self.analyzer.analyze_contract(
            contract_content=content,
            contract_type=contract_type,
            analysis_depth=settings.CONTRACT_ANALYSIS_DEPTH
        )

        # Create contract record
        contract = Contract(
            business_id=business_id,
            title=title,
            contract_type=contract_type,
            parties=parties,
            content=content,
            status="draft",
            risk_score=analysis["risk_score"],
            analysis_summary=analysis["analysis_summary"]
        )
        self.db.add(contract)
        self.db.commit()
        self.db.refresh(contract)

        # Identify and store clauses
        clauses = await self.analyzer.identify_clauses(content)
        for clause_data in clauses:
            clause = ContractClause(
                contract_id=contract.id,
                clause_type=clause_data.get("clause_type", "General"),
                content=clause_data.get("content", ""),
                risk_level=clause_data.get("risk_level", "Medium")
            )
            self.db.add(clause)

        self.db.commit()

        logger.info(f"Created contract '{title}' with {len(clauses)} clauses identified")
        return contract

    async def generate_negotiation_response(
        self,
        contract: Contract,
        incoming_proposal: str,
        negotiation_goals: Optional[List[str]] = None
    ) -> str:
        """
        Generate an intelligent negotiation response to a proposal

        Args:
            contract: The contract being negotiated
            incoming_proposal: The other party's proposal or counteroffer
            negotiation_goals: List of goals/priorities for this negotiation

        Returns:
            AI-generated negotiation response
        """
        # Get negotiation history
        previous_rounds = self.db.query(Negotiation).filter(
            Negotiation.contract_id == contract.id
        ).order_by(Negotiation.round_number).all()

        # Build context
        context = f"""You are negotiating the following contract on behalf of your client:

CONTRACT DETAILS:
Title: {contract.title}
Type: {contract.contract_type}
Parties: {', '.join(contract.parties)}
Risk Assessment: {contract.risk_score}/1.0
Analysis Summary:
{contract.analysis_summary}

"""

        if negotiation_goals:
            context += f"\nNEGOTIATION GOALS:\n"
            for i, goal in enumerate(negotiation_goals, 1):
                context += f"{i}. {goal}\n"

        if previous_rounds:
            context += "\nPREVIOUS NEGOTIATION ROUNDS:\n"
            for round in previous_rounds:
                context += f"\nRound {round.round_number} - {round.party}:\n{round.proposal}\n"

        context += f"""
INCOMING PROPOSAL/COUNTEROFFER:
{incoming_proposal}

Please analyze this proposal and provide:
1. Assessment of the proposal (favorable, neutral, or unfavorable)
2. Key concerns or issues
3. Recommended counter-proposal or response
4. Specific clauses or terms to push for
5. Terms you can potentially concede on

Generate a professional negotiation response that:
- Acknowledges the other party's proposal
- Addresses concerns diplomatically
- Makes clear counter-proposals
- Maintains a collaborative tone
- Protects your client's interests

Format as a professional business communication.
"""

        messages = [
            {
                "role": "system",
                "content": "You are an experienced contract negotiator with expertise in business law. You are skilled at finding win-win solutions while protecting your client's interests."
            },
            {"role": "user", "content": context}
        ]

        try:
            response = await self.ai_provider.generate_completion(
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )

            return response

        except Exception as e:
            logger.error(f"Error generating negotiation response: {e}")
            raise

    async def process_negotiation_round(
        self,
        contract_id: int,
        party: str,
        proposal: str,
        negotiation_goals: Optional[List[str]] = None
    ) -> Negotiation:
        """
        Process a round of negotiation

        Args:
            contract_id: ID of the contract
            party: Party making the proposal
            proposal: The proposal text
            negotiation_goals: Negotiation goals (if generating AI response)

        Returns:
            Negotiation record
        """
        contract = self.db.query(Contract).filter(Contract.id == contract_id).first()
        if not contract:
            raise ValueError(f"Contract {contract_id} not found")

        # Get current round number
        last_round = self.db.query(Negotiation).filter(
            Negotiation.contract_id == contract_id
        ).order_by(Negotiation.round_number.desc()).first()

        round_number = (last_round.round_number + 1) if last_round else 1

        # Check if we've exceeded max rounds
        if round_number > settings.NEGOTIATION_MAX_ROUNDS:
            logger.warning(f"Max negotiation rounds ({settings.NEGOTIATION_MAX_ROUNDS}) exceeded")

        # Generate AI analysis and response
        analysis = await self._analyze_proposal(contract, proposal)
        ai_response = await self.generate_negotiation_response(
            contract, proposal, negotiation_goals
        )

        # Create negotiation record
        negotiation = Negotiation(
            contract_id=contract_id,
            round_number=round_number,
            party=party,
            proposal=proposal,
            ai_analysis=analysis,
            ai_response=ai_response,
            status="proposed"
        )
        self.db.add(negotiation)

        # Update contract status
        contract.status = "under_negotiation"
        contract.updated_at = datetime.utcnow()

        self.db.commit()
        self.db.refresh(negotiation)

        logger.info(f"Processed negotiation round {round_number} for contract {contract_id}")
        return negotiation

    async def _analyze_proposal(self, contract: Contract, proposal: str) -> str:
        """Analyze a negotiation proposal"""
        prompt = f"""Briefly analyze this contract proposal:

Original Contract Type: {contract.contract_type}
Original Risk Score: {contract.risk_score}

PROPOSAL:
{proposal}

Provide a brief analysis (3-4 sentences) covering:
1. Whether this improves or worsens terms
2. Key changes to note
3. Recommendation (accept, counter, reject)
"""

        messages = [
            {"role": "system", "content": "You are a contract analysis expert."},
            {"role": "user", "content": prompt}
        ]

        try:
            analysis = await self.ai_provider.generate_completion(
                messages=messages,
                temperature=0.3,
                max_tokens=300
            )
            return analysis
        except Exception as e:
            logger.error(f"Error analyzing proposal: {e}")
            return "Analysis unavailable"

    def accept_proposal(self, negotiation_id: int) -> Negotiation:
        """Accept a negotiation proposal"""
        negotiation = self.db.query(Negotiation).filter(
            Negotiation.id == negotiation_id
        ).first()

        if negotiation:
            negotiation.status = "accepted"
            contract = negotiation.contract
            contract.status = "finalized"
            contract.updated_at = datetime.utcnow()

            self.db.commit()
            self.db.refresh(negotiation)

            logger.info(f"Accepted negotiation {negotiation_id}")

        return negotiation

    def reject_proposal(self, negotiation_id: int, reason: Optional[str] = None) -> Negotiation:
        """Reject a negotiation proposal"""
        negotiation = self.db.query(Negotiation).filter(
            Negotiation.id == negotiation_id
        ).first()

        if negotiation:
            negotiation.status = "rejected"
            if reason:
                negotiation.ai_analysis += f"\n\nRejection Reason: {reason}"

            self.db.commit()
            self.db.refresh(negotiation)

            logger.info(f"Rejected negotiation {negotiation_id}")

        return negotiation


class BetaTester:
    """
    Beta testing framework for contract negotiation
    """

    def __init__(self, db: Session):
        self.db = db

    def log_negotiation_outcome(
        self,
        contract_id: int,
        outcome: str,
        feedback: Optional[str] = None,
        metrics: Optional[Dict[str, Any]] = None
    ):
        """Log beta testing outcomes"""
        logger.info(f"Beta Test - Contract {contract_id}: {outcome}")

        if feedback:
            logger.info(f"Beta Feedback: {feedback}")

        if metrics:
            logger.info(f"Beta Metrics: {metrics}")

        # In a real implementation, you'd store this in a dedicated beta_test_results table

    def get_negotiation_metrics(self, contract_id: int) -> Dict[str, Any]:
        """Get metrics for a contract negotiation"""
        contract = self.db.query(Contract).filter(Contract.id == contract_id).first()

        if not contract:
            return {}

        negotiations = contract.negotiations

        return {
            "total_rounds": len(negotiations),
            "status": contract.status,
            "risk_score": contract.risk_score,
            "duration_days": (datetime.utcnow() - contract.created_at).days,
            "accepted_proposals": len([n for n in negotiations if n.status == "accepted"]),
            "rejected_proposals": len([n for n in negotiations if n.status == "rejected"])
        }
