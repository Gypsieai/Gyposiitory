"""
Contract Negotiation API routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from src.core.database import get_db, Contract, Negotiation
from src.contract_negotiation.negotiator import ContractNegotiator, ContractAnalyzer, BetaTester

router = APIRouter()


class ContractCreate(BaseModel):
    business_id: int
    title: str
    contract_type: str
    content: str
    parties: List[str]


class ContractResponse(BaseModel):
    id: int
    business_id: int
    title: str
    contract_type: str
    status: str
    risk_score: Optional[float]
    analysis_summary: Optional[str]

    class Config:
        from_attributes = True


class NegotiationProposal(BaseModel):
    party: str
    proposal: str
    negotiation_goals: Optional[List[str]] = None


class NegotiationResponse(BaseModel):
    id: int
    contract_id: int
    round_number: int
    party: str
    proposal: str
    ai_analysis: Optional[str]
    ai_response: Optional[str]
    status: str

    class Config:
        from_attributes = True


@router.post("/", response_model=ContractResponse)
async def create_contract(contract: ContractCreate, db: Session = Depends(get_db)):
    """Create and analyze a new contract"""
    negotiator = ContractNegotiator(db)

    try:
        new_contract = await negotiator.create_contract_analysis(
            business_id=contract.business_id,
            title=contract.title,
            contract_type=contract.contract_type,
            content=contract.content,
            parties=contract.parties
        )

        return new_contract

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating contract: {str(e)}")


@router.get("/{contract_id}", response_model=ContractResponse)
def get_contract(contract_id: int, db: Session = Depends(get_db)):
    """Get a contract by ID"""
    contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")

    return contract


@router.get("/", response_model=List[ContractResponse])
def list_contracts(
    business_id: Optional[int] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List contracts with optional filters"""
    query = db.query(Contract)

    if business_id:
        query = query.filter(Contract.business_id == business_id)

    if status:
        query = query.filter(Contract.status == status)

    contracts = query.offset(skip).limit(limit).all()
    return contracts


@router.post("/{contract_id}/negotiate", response_model=NegotiationResponse)
async def submit_negotiation_proposal(
    contract_id: int,
    proposal: NegotiationProposal,
    db: Session = Depends(get_db)
):
    """Submit a negotiation proposal and get AI response"""
    negotiator = ContractNegotiator(db)

    try:
        negotiation = await negotiator.process_negotiation_round(
            contract_id=contract_id,
            party=proposal.party,
            proposal=proposal.proposal,
            negotiation_goals=proposal.negotiation_goals
        )

        return negotiation

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing negotiation: {str(e)}")


@router.get("/{contract_id}/negotiations", response_model=List[NegotiationResponse])
def get_contract_negotiations(contract_id: int, db: Session = Depends(get_db)):
    """Get all negotiation rounds for a contract"""
    contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")

    negotiations = db.query(Negotiation).filter(
        Negotiation.contract_id == contract_id
    ).order_by(Negotiation.round_number).all()

    return negotiations


@router.post("/negotiations/{negotiation_id}/accept", response_model=NegotiationResponse)
def accept_negotiation(negotiation_id: int, db: Session = Depends(get_db)):
    """Accept a negotiation proposal"""
    negotiator = ContractNegotiator(db)
    negotiation = negotiator.accept_proposal(negotiation_id)

    if not negotiation:
        raise HTTPException(status_code=404, detail="Negotiation not found")

    return negotiation


@router.post("/negotiations/{negotiation_id}/reject")
def reject_negotiation(
    negotiation_id: int,
    reason: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Reject a negotiation proposal"""
    negotiator = ContractNegotiator(db)
    negotiation = negotiator.reject_proposal(negotiation_id, reason)

    if not negotiation:
        raise HTTPException(status_code=404, detail="Negotiation not found")

    return negotiation


@router.post("/{contract_id}/analyze")
async def analyze_contract(contract_id: int, db: Session = Depends(get_db)):
    """Re-analyze a contract"""
    contract = db.query(Contract).filter(Contract.id == contract_id).first()
    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")

    analyzer = ContractAnalyzer()

    try:
        analysis = await analyzer.analyze_contract(
            contract_content=contract.content,
            contract_type=contract.contract_type,
            analysis_depth="comprehensive"
        )

        return analysis

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing contract: {str(e)}")


@router.get("/{contract_id}/metrics")
def get_negotiation_metrics(contract_id: int, db: Session = Depends(get_db)):
    """Get beta testing metrics for a contract negotiation"""
    tester = BetaTester(db)
    metrics = tester.get_negotiation_metrics(contract_id)

    if not metrics:
        raise HTTPException(status_code=404, detail="Contract not found")

    return metrics
