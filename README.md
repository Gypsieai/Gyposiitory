# Gyposiitory - AI-Powered Business Automation Platform

A comprehensive AI automation platform featuring three powerful systems:

1. **Gypsie AI Chatbot** - Customizable AI chatbots for small businesses
2. **Invoice & Payment Follow-Up Automation** - Intelligent freelancer payment tracking
3. **Autonomous Contract Negotiation Agent** - AI-powered contract analysis and negotiation

## Features

### 🤖 Gypsie AI Chatbot System
- Fully customizable AI chatbots for any business
- Multi-tenant architecture supporting unlimited businesses
- Context-aware conversations with business-specific knowledge
- Easy integration via REST API or SDK
- Webhook support for external integrations

### 💰 Invoice & Payment Follow-Up Automation
- Automated invoice tracking and management
- Intelligent payment reminder scheduling
- Personalized follow-up messages based on client history
- Multi-channel communication (Email, SMS, Slack)
- Payment analytics and cash flow insights
- Overdue payment escalation workflows

### 📄 Autonomous AI Contract Negotiation Agent
- Automated contract analysis and risk assessment
- AI-powered negotiation suggestions
- Clause comparison against industry standards
- Multi-party negotiation support
- Version tracking and change management
- Beta testing framework for continuous improvement

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Initialize database
python scripts/init_db.py

# Run the platform
python main.py
```

## API Documentation

Once running, access the API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   API Gateway (FastAPI)                  │
├─────────────────┬─────────────────┬─────────────────────┤
│   Gypsie AI     │   Invoice       │   Contract          │
│   Chatbot       │   Automation    │   Negotiation       │
│   System        │   System        │   Agent             │
└─────────────────┴─────────────────┴─────────────────────┘
         │                │                   │
         └────────────────┴───────────────────┘
                          │
                  ┌───────┴────────┐
                  │   Database     │
                  │  (PostgreSQL)  │
                  └────────────────┘
```

## Tech Stack

- **Language**: Python 3.11+
- **Web Framework**: FastAPI
- **AI/ML**: OpenAI GPT-4, Anthropic Claude
- **Database**: PostgreSQL / SQLite
- **Task Queue**: Celery + Redis
- **Email**: SendGrid / SMTP
- **Deployment**: Docker, Kubernetes

## Environment Variables

```env
# AI Provider
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key

# Database
DATABASE_URL=postgresql://user:pass@localhost/gyposiitory

# Email
SENDGRID_API_KEY=your_sendgrid_key
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email
SMTP_PASSWORD=your_password

# Redis (for task queue)
REDIS_URL=redis://localhost:6379
```

## License

MIT License - see LICENSE file for details
