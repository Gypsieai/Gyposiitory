"""
Database configuration and models
"""

from datetime import datetime
from typing import AsyncGenerator
from sqlalchemy import create_engine, Column, Integer, String, Text, Float, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base, relationship, Session
from src.core.config import settings

# Create Base class for models
Base = declarative_base()

# Database engines
if settings.DATABASE_URL.startswith("sqlite"):
    # For SQLite
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=settings.DEBUG
    )
else:
    # For PostgreSQL
    engine = create_engine(settings.DATABASE_URL, echo=settings.DEBUG)

# Session factory
SessionLocal = lambda: Session(bind=engine)


# ============= MODELS =============

class Business(Base):
    """Business/Client entity"""
    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, index=True)
    phone = Column(String(50))
    industry = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    chatbot_configs = relationship("ChatbotConfig", back_populates="business")
    invoices = relationship("Invoice", back_populates="business")
    contracts = relationship("Contract", back_populates="business")


class ChatbotConfig(Base):
    """Gypsie chatbot configuration per business"""
    __tablename__ = "chatbot_configs"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    name = Column(String(255), nullable=False)
    system_prompt = Column(Text)
    knowledge_base = Column(JSON)  # Store custom knowledge as JSON
    personality = Column(String(50), default="professional")
    temperature = Column(Float, default=0.7)
    max_tokens = Column(Integer, default=1000)
    ai_provider = Column(String(50), default="openai")
    model = Column(String(100), default="gpt-4-turbo-preview")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="chatbot_configs")
    conversations = relationship("Conversation", back_populates="chatbot")


class Conversation(Base):
    """Chat conversation history"""
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    chatbot_id = Column(Integer, ForeignKey("chatbot_configs.id"), nullable=False)
    session_id = Column(String(255), index=True)
    user_id = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    chatbot = relationship("ChatbotConfig", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")


class Message(Base):
    """Individual chat messages"""
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False)
    role = Column(String(50), nullable=False)  # user, assistant, system
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

    # Relationships
    conversation = relationship("Conversation", back_populates="messages")


class Invoice(Base):
    """Freelancer invoices"""
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    invoice_number = Column(String(100), unique=True, index=True)
    client_name = Column(String(255), nullable=False)
    client_email = Column(String(255), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="USD")
    issue_date = Column(DateTime, nullable=False)
    due_date = Column(DateTime, nullable=False)
    status = Column(String(50), default="pending")  # pending, paid, overdue, cancelled
    description = Column(Text)
    payment_terms = Column(Text)
    last_reminder_sent = Column(DateTime)
    reminder_count = Column(Integer, default=0)
    paid_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="invoices")
    follow_ups = relationship("InvoiceFollowUp", back_populates="invoice", cascade="all, delete-orphan")


class InvoiceFollowUp(Base):
    """Invoice follow-up history"""
    __tablename__ = "invoice_follow_ups"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    follow_up_type = Column(String(50))  # reminder, escalation, custom
    message_sent = Column(Text)
    channel = Column(String(50))  # email, sms, slack
    sent_at = Column(DateTime, default=datetime.utcnow)
    response_received = Column(Boolean, default=False)
    response_text = Column(Text)

    # Relationships
    invoice = relationship("Invoice", back_populates="follow_ups")


class Contract(Base):
    """Contracts for negotiation"""
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    contract_type = Column(String(100))  # service_agreement, nda, employment, etc.
    parties = Column(JSON)  # Store parties as JSON array
    content = Column(Text, nullable=False)
    status = Column(String(50), default="draft")  # draft, under_negotiation, finalized, signed
    risk_score = Column(Float)
    analysis_summary = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    business = relationship("Business", back_populates="contracts")
    negotiations = relationship("Negotiation", back_populates="contract", cascade="all, delete-orphan")
    clauses = relationship("ContractClause", back_populates="contract", cascade="all, delete-orphan")


class ContractClause(Base):
    """Individual contract clauses for analysis"""
    __tablename__ = "contract_clauses"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    clause_type = Column(String(100))  # liability, payment, termination, etc.
    content = Column(Text, nullable=False)
    risk_level = Column(String(50))  # low, medium, high
    analysis = Column(Text)
    suggested_changes = Column(Text)

    # Relationships
    contract = relationship("Contract", back_populates="clauses")


class Negotiation(Base):
    """Negotiation rounds and messages"""
    __tablename__ = "negotiations"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    round_number = Column(Integer, default=1)
    party = Column(String(255))  # Which party made this proposal
    proposal = Column(Text, nullable=False)
    ai_analysis = Column(Text)
    ai_response = Column(Text)
    status = Column(String(50))  # proposed, accepted, rejected, countered
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    contract = relationship("Contract", back_populates="negotiations")


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)


def get_db() -> Session:
    """Database session dependency"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
