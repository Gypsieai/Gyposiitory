"""
Gypsie AI Chatbot - Customizable AI chatbot for small businesses
"""

from typing import List, Dict, Optional, Any
from datetime import datetime
import logging
import json
from sqlalchemy.orm import Session
from src.core.database import ChatbotConfig, Conversation, Message, Business
from src.core.ai_provider import get_ai_provider
from src.core.config import settings

logger = logging.getLogger(__name__)


class GypsieChat bot:
    """
    Customizable AI chatbot instance
    Each business can have their own chatbot with unique personality and knowledge
    """

    def __init__(self, chatbot_config: ChatbotConfig):
        self.config = chatbot_config
        self.ai_provider = get_ai_provider(
            provider_name=chatbot_config.ai_provider,
            model=chatbot_config.model
        )

    def _build_system_prompt(self) -> str:
        """Build the system prompt with custom business context"""
        base_prompt = f"""You are {self.config.name}, an AI assistant for {self.config.business.name}.

Your personality is: {self.config.personality}

"""
        if self.config.system_prompt:
            base_prompt += f"{self.config.system_prompt}\n\n"

        if self.config.knowledge_base:
            base_prompt += "Here is important information about the business:\n"
            base_prompt += json.dumps(self.config.knowledge_base, indent=2)
            base_prompt += "\n\n"

        base_prompt += """Guidelines:
- Be helpful, friendly, and professional
- Use the business knowledge provided to answer questions accurately
- If you don't know something, admit it rather than making up information
- Keep responses concise and relevant
- Always maintain the personality specified
"""
        return base_prompt

    def _get_conversation_messages(
        self,
        conversation: Conversation,
        max_messages: Optional[int] = None
    ) -> List[Dict[str, str]]:
        """Get formatted conversation history"""
        max_messages = max_messages or settings.CHATBOT_MAX_CONTEXT_MESSAGES

        messages = []

        # Add system prompt
        messages.append({
            "role": "system",
            "content": self._build_system_prompt()
        })

        # Add conversation history (most recent messages)
        recent_messages = sorted(
            conversation.messages,
            key=lambda m: m.timestamp
        )[-max_messages:]

        for msg in recent_messages:
            messages.append({
                "role": msg.role,
                "content": msg.content
            })

        return messages

    async def chat(
        self,
        user_message: str,
        conversation: Conversation,
        db: Session,
        stream: bool = False
    ) -> str:
        """
        Process a chat message and return response

        Args:
            user_message: The user's message
            conversation: The conversation object
            db: Database session
            stream: Whether to stream the response

        Returns:
            The assistant's response
        """
        try:
            # Save user message
            user_msg = Message(
                conversation_id=conversation.id,
                role="user",
                content=user_message,
                timestamp=datetime.utcnow()
            )
            db.add(user_msg)
            db.commit()

            # Get conversation history
            messages = self._get_conversation_messages(conversation)

            # Add current user message
            messages.append({
                "role": "user",
                "content": user_message
            })

            # Generate response
            if stream:
                # For streaming, we'll return an async generator
                response_content = ""
                async for chunk in self.ai_provider.generate_streaming_completion(
                    messages=messages,
                    temperature=self.config.temperature,
                    max_tokens=self.config.max_tokens
                ):
                    response_content += chunk
                    yield chunk

                # Save complete response
                assistant_msg = Message(
                    conversation_id=conversation.id,
                    role="assistant",
                    content=response_content,
                    timestamp=datetime.utcnow()
                )
                db.add(assistant_msg)
                db.commit()
            else:
                # Non-streaming response
                response = await self.ai_provider.generate_completion(
                    messages=messages,
                    temperature=self.config.temperature,
                    max_tokens=self.config.max_tokens
                )

                # Save assistant response
                assistant_msg = Message(
                    conversation_id=conversation.id,
                    role="assistant",
                    content=response,
                    timestamp=datetime.utcnow()
                )
                db.add(assistant_msg)
                db.commit()

                return response

        except Exception as e:
            logger.error(f"Error in chatbot conversation: {e}")
            raise


class ChatbotManager:
    """Manager for chatbot operations"""

    @staticmethod
    def create_chatbot(
        db: Session,
        business_id: int,
        name: str,
        system_prompt: Optional[str] = None,
        knowledge_base: Optional[Dict[str, Any]] = None,
        personality: str = "professional",
        **kwargs
    ) -> ChatbotConfig:
        """Create a new chatbot configuration"""
        chatbot_config = ChatbotConfig(
            business_id=business_id,
            name=name,
            system_prompt=system_prompt,
            knowledge_base=knowledge_base,
            personality=personality,
            **kwargs
        )
        db.add(chatbot_config)
        db.commit()
        db.refresh(chatbot_config)

        logger.info(f"Created chatbot '{name}' for business {business_id}")
        return chatbot_config

    @staticmethod
    def get_chatbot(db: Session, chatbot_id: int) -> Optional[ChatbotConfig]:
        """Get chatbot configuration by ID"""
        return db.query(ChatbotConfig).filter(ChatbotConfig.id == chatbot_id).first()

    @staticmethod
    def create_conversation(
        db: Session,
        chatbot_id: int,
        session_id: str,
        user_id: Optional[str] = None
    ) -> Conversation:
        """Create a new conversation"""
        conversation = Conversation(
            chatbot_id=chatbot_id,
            session_id=session_id,
            user_id=user_id
        )
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        logger.info(f"Created conversation {conversation.id} for chatbot {chatbot_id}")
        return conversation

    @staticmethod
    def get_conversation(
        db: Session,
        conversation_id: Optional[int] = None,
        session_id: Optional[str] = None
    ) -> Optional[Conversation]:
        """Get a conversation by ID or session_id"""
        query = db.query(Conversation)

        if conversation_id:
            return query.filter(Conversation.id == conversation_id).first()
        elif session_id:
            return query.filter(Conversation.session_id == session_id).first()

        return None

    @staticmethod
    def update_knowledge_base(
        db: Session,
        chatbot_id: int,
        knowledge_base: Dict[str, Any]
    ) -> ChatbotConfig:
        """Update chatbot's knowledge base"""
        chatbot = db.query(ChatbotConfig).filter(ChatbotConfig.id == chatbot_id).first()
        if chatbot:
            chatbot.knowledge_base = knowledge_base
            chatbot.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(chatbot)
            logger.info(f"Updated knowledge base for chatbot {chatbot_id}")

        return chatbot
