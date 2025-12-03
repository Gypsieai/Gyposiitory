"""
Gypsie Chatbot API routes
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from src.core.database import get_db
from src.gypsie_chatbot.chatbot import ChatbotManager, GypsieChat bot
import uuid

router = APIRouter()


class ChatbotCreate(BaseModel):
    business_id: int
    name: str
    system_prompt: Optional[str] = None
    knowledge_base: Optional[Dict[str, Any]] = None
    personality: str = "professional"
    temperature: float = 0.7
    max_tokens: int = 1000
    ai_provider: str = "openai"
    model: str = "gpt-4-turbo-preview"


class ChatbotResponse(BaseModel):
    id: int
    business_id: int
    name: str
    personality: str
    is_active: bool

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None
    user_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    session_id: str
    conversation_id: int


@router.post("/", response_model=ChatbotResponse)
def create_chatbot(chatbot: ChatbotCreate, db: Session = Depends(get_db)):
    """Create a new chatbot configuration"""
    chatbot_config = ChatbotManager.create_chatbot(
        db=db,
        **chatbot.dict()
    )
    return chatbot_config


@router.get("/{chatbot_id}", response_model=ChatbotResponse)
def get_chatbot(chatbot_id: int, db: Session = Depends(get_db)):
    """Get chatbot configuration"""
    chatbot = ChatbotManager.get_chatbot(db, chatbot_id)
    if not chatbot:
        raise HTTPException(status_code=404, detail="Chatbot not found")

    return chatbot


@router.post("/{chatbot_id}/chat", response_model=ChatResponse)
async def chat(chatbot_id: int, message: ChatMessage, db: Session = Depends(get_db)):
    """Send a message to the chatbot"""
    # Get chatbot configuration
    chatbot_config = ChatbotManager.get_chatbot(db, chatbot_id)
    if not chatbot_config:
        raise HTTPException(status_code=404, detail="Chatbot not found")

    if not chatbot_config.is_active:
        raise HTTPException(status_code=400, detail="Chatbot is not active")

    # Get or create conversation
    session_id = message.session_id or str(uuid.uuid4())
    conversation = ChatbotManager.get_conversation(db, session_id=session_id)

    if not conversation:
        conversation = ChatbotManager.create_conversation(
            db=db,
            chatbot_id=chatbot_id,
            session_id=session_id,
            user_id=message.user_id
        )

    # Create chatbot instance and get response
    chatbot = GypsieChat bot(chatbot_config)

    try:
        response = await chatbot.chat(
            user_message=message.message,
            conversation=conversation,
            db=db,
            stream=False
        )

        return ChatResponse(
            response=response,
            session_id=session_id,
            conversation_id=conversation.id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@router.put("/{chatbot_id}/knowledge", response_model=ChatbotResponse)
def update_knowledge_base(
    chatbot_id: int,
    knowledge_base: Dict[str, Any],
    db: Session = Depends(get_db)
):
    """Update chatbot's knowledge base"""
    chatbot = ChatbotManager.update_knowledge_base(db, chatbot_id, knowledge_base)
    if not chatbot:
        raise HTTPException(status_code=404, detail="Chatbot not found")

    return chatbot
