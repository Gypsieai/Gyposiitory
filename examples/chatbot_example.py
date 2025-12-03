"""
Example: Creating and using a custom AI chatbot
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.database import SessionLocal, Business
from src.gypsie_chatbot.chatbot import ChatbotManager, GypsieChat bot


async def main():
    """Example chatbot usage"""
    db = SessionLocal()

    try:
        print("="*60)
        print("Gypsie AI Chatbot Example")
        print("="*60)

        # Get or create a business
        business = db.query(Business).first()
        if not business:
            print("\nNo business found. Creating sample business...")
            business = Business(
                name="Example Tech Co",
                email="contact@exampletech.com",
                industry="Technology"
            )
            db.add(business)
            db.commit()
            db.refresh(business)
            print(f"✓ Created business: {business.name}")

        # Create a chatbot
        print("\nCreating AI chatbot...")
        chatbot_config = ChatbotManager.create_chatbot(
            db=db,
            business_id=business.id,
            name="TechBot",
            system_prompt="You are a knowledgeable AI assistant for a technology company.",
            knowledge_base={
                "services": [
                    "Cloud Infrastructure",
                    "Web Development",
                    "AI/ML Solutions",
                    "Mobile Apps"
                ],
                "pricing": {
                    "consulting": "$150/hour",
                    "projects": "Starting at $5,000"
                },
                "contact": "contact@exampletech.com",
                "hours": "Monday-Friday, 9 AM - 6 PM EST"
            },
            personality="professional and helpful",
            temperature=0.7
        )
        print(f"✓ Created chatbot: {chatbot_config.name}")

        # Create a conversation
        session_id = "demo-session-001"
        conversation = ChatbotManager.create_conversation(
            db=db,
            chatbot_id=chatbot_config.id,
            session_id=session_id,
            user_id="demo-user"
        )
        print(f"✓ Started conversation: {conversation.id}")

        # Create chatbot instance
        chatbot = GypsieChat bot(chatbot_config)

        # Example conversations
        questions = [
            "What services do you offer?",
            "What are your pricing rates?",
            "How can I contact you?",
        ]

        print("\n" + "="*60)
        print("Chat Conversation")
        print("="*60 + "\n")

        for question in questions:
            print(f"User: {question}")

            response = await chatbot.chat(
                user_message=question,
                conversation=conversation,
                db=db,
                stream=False
            )

            print(f"Bot: {response}\n")

        print("="*60)
        print("✓ Conversation complete!")
        print("="*60)

    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
