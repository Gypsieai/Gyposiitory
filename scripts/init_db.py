#!/usr/bin/env python3
"""
Database initialization script
Creates all database tables and optionally seeds sample data
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.database import init_db, SessionLocal, Business, ChatbotConfig
from src.core.config import settings
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_tables():
    """Create all database tables"""
    logger.info("Creating database tables...")
    init_db()
    logger.info("✓ Database tables created successfully")


def seed_sample_data():
    """Seed sample data for testing"""
    logger.info("Seeding sample data...")
    db = SessionLocal()

    try:
        # Create a sample business
        business = Business(
            name="Acme Freelancing",
            email="contact@acmefreelancing.com",
            phone="+1-555-0100",
            industry="Software Development"
        )
        db.add(business)
        db.commit()
        db.refresh(business)

        logger.info(f"✓ Created sample business: {business.name}")

        # Create a sample chatbot
        chatbot = ChatbotConfig(
            business_id=business.id,
            name="Acme Assistant",
            system_prompt="You are a helpful AI assistant for Acme Freelancing, a software development company.",
            knowledge_base={
                "services": [
                    "Web Development",
                    "Mobile App Development",
                    "Cloud Infrastructure",
                    "AI/ML Consulting"
                ],
                "pricing": "Hourly rates from $100-200/hour depending on service",
                "availability": "Monday-Friday, 9 AM - 6 PM EST"
            },
            personality="professional",
            temperature=0.7,
            ai_provider=settings.DEFAULT_AI_PROVIDER,
            model=settings.DEFAULT_MODEL
        )
        db.add(chatbot)
        db.commit()

        logger.info(f"✓ Created sample chatbot: {chatbot.name}")
        logger.info("✓ Sample data seeded successfully")

    except Exception as e:
        logger.error(f"Error seeding data: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def main():
    """Main initialization function"""
    print(f"\n{'='*60}")
    print(f"Gyposiitory Database Initialization")
    print(f"{'='*60}\n")

    print(f"Database URL: {settings.DATABASE_URL}\n")

    # Create tables
    create_tables()

    # Ask if user wants sample data
    response = input("\nWould you like to seed sample data? (y/n): ").lower().strip()

    if response == 'y':
        seed_sample_data()
    else:
        logger.info("Skipping sample data")

    print(f"\n{'='*60}")
    print("✓ Database initialization complete!")
    print(f"{'='*60}\n")

    print("Next steps:")
    print("1. Copy .env.example to .env and configure your API keys")
    print("2. Run: python main.py")
    print("3. Visit http://localhost:8000/docs for API documentation\n")


if __name__ == "__main__":
    main()
