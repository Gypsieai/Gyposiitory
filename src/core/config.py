"""
Application configuration management
"""

from typing import List, Literal
from pydantic_settings import BaseSettings
from pydantic import Field
import json


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "Gyposiitory"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    SECRET_KEY: str = Field(..., min_length=32)
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    # AI Provider
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None
    DEFAULT_AI_PROVIDER: Literal["openai", "anthropic"] = "openai"
    DEFAULT_MODEL: str = "gpt-4-turbo-preview"

    # Database
    DATABASE_URL: str = "sqlite:///./gyposiitory.db"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Email
    EMAIL_PROVIDER: Literal["smtp", "sendgrid"] = "smtp"
    SENDGRID_API_KEY: str | None = None
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    DEFAULT_FROM_EMAIL: str = "noreply@gyposiitory.com"

    # Invoice Automation
    INVOICE_CHECK_INTERVAL_HOURS: int = 24
    PAYMENT_REMINDER_DAYS: str = "[7, 14, 21, 30]"
    OVERDUE_ESCALATION_DAYS: int = 45

    # Contract Negotiation
    CONTRACT_ANALYSIS_DEPTH: Literal["quick", "standard", "comprehensive"] = "comprehensive"
    BETA_TESTING_MODE: bool = True
    NEGOTIATION_MAX_ROUNDS: int = 5

    # Chatbot
    CHATBOT_MAX_CONTEXT_MESSAGES: int = 20
    CHATBOT_DEFAULT_TEMPERATURE: float = 0.7
    CHATBOT_MAX_TOKENS: int = 1000

    # Security
    JWT_SECRET_KEY: str = Field(..., min_length=32)
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/gyposiitory.log"

    class Config:
        env_file = ".env"
        case_sensitive = True

    def get_payment_reminder_days(self) -> List[int]:
        """Parse payment reminder days from JSON string"""
        return json.loads(self.PAYMENT_REMINDER_DAYS)


# Global settings instance
settings = Settings()
