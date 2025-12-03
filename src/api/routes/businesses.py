"""
Business management API routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from src.core.database import get_db, Business

router = APIRouter()


class BusinessCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    industry: Optional[str] = None


class BusinessResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str]
    industry: Optional[str]

    class Config:
        from_attributes = True


@router.post("/", response_model=BusinessResponse)
def create_business(business: BusinessCreate, db: Session = Depends(get_db)):
    """Create a new business"""
    # Check if business with email already exists
    existing = db.query(Business).filter(Business.email == business.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Business with this email already exists")

    db_business = Business(**business.dict())
    db.add(db_business)
    db.commit()
    db.refresh(db_business)

    return db_business


@router.get("/{business_id}", response_model=BusinessResponse)
def get_business(business_id: int, db: Session = Depends(get_db)):
    """Get a business by ID"""
    business = db.query(Business).filter(Business.id == business_id).first()
    if not business:
        raise HTTPException(status_code=404, detail="Business not found")

    return business


@router.get("/", response_model=List[BusinessResponse])
def list_businesses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all businesses"""
    businesses = db.query(Business).offset(skip).limit(limit).all()
    return businesses
