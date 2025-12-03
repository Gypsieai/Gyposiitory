# Quick Start Guide

Get up and running with Gyposiitory in minutes!

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- OpenAI API key OR Anthropic API key

## Installation

### 1. Clone and Setup

```bash
cd Gyposiitory
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=sk-your-key-here
SECRET_KEY=your-secret-key-at-least-32-characters-long
JWT_SECRET_KEY=another-secret-key-at-least-32-characters-long
```

### 3. Initialize Database

```bash
python scripts/init_db.py
```

This will create the database and optionally seed sample data.

### 4. Run the Application

```bash
python main.py
```

The API will be available at: http://localhost:8000

## First Steps

### View API Documentation

Open your browser and visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Test the API

```bash
# Health check
curl http://localhost:8000/health

# Create a business
curl -X POST "http://localhost:8000/api/v1/businesses/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Business",
    "email": "contact@mybusiness.com",
    "industry": "Consulting"
  }'
```

## Usage Examples

### 1. Set Up a Custom AI Chatbot

```bash
# Create a chatbot for your business
curl -X POST "http://localhost:8000/api/v1/chatbot/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "name": "Support Bot",
    "system_prompt": "You are a helpful customer support assistant.",
    "knowledge_base": {
      "products": ["Product A", "Product B"],
      "support_hours": "9 AM - 5 PM EST"
    },
    "personality": "friendly"
  }'

# Chat with your bot
curl -X POST "http://localhost:8000/api/v1/chatbot/1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What products do you offer?"
  }'
```

### 2. Manage Invoices with AI

```bash
# Create an invoice
curl -X POST "http://localhost:8000/api/v1/invoices/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "invoice_number": "INV-001",
    "client_name": "Acme Corp",
    "client_email": "billing@acme.com",
    "amount": 5000,
    "issue_date": "2025-12-01T00:00:00",
    "due_date": "2025-12-31T00:00:00",
    "description": "Consulting services"
  }'

# Send AI-generated payment reminder
curl -X POST "http://localhost:8000/api/v1/invoices/1/send-reminder"

# View analytics
curl "http://localhost:8000/api/v1/invoices/analytics/1"
```

### 3. AI Contract Negotiation

```bash
# Upload and analyze a contract
curl -X POST "http://localhost:8000/api/v1/contracts/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "title": "Service Agreement",
    "contract_type": "service_agreement",
    "parties": ["My Business", "Client"],
    "content": "Full contract text here..."
  }'

# Negotiate with AI assistance
curl -X POST "http://localhost:8000/api/v1/contracts/1/negotiate" \
  -H "Content-Type: application/json" \
  -d '{
    "party": "Client",
    "proposal": "We would like to adjust payment terms...",
    "negotiation_goals": ["Protect interests", "Maintain relationship"]
  }'
```

## Development Mode

For development with auto-reload:

```bash
# The application already runs in debug mode by default
# Check your .env file: DEBUG=True
python main.py
```

## Scheduled Tasks

For production, you'll want to set up scheduled tasks for automated invoice reminders:

```bash
# Add to cron or use a task scheduler
# Run every 24 hours
0 0 * * * curl -X POST "http://localhost:8000/api/v1/invoices/process-reminders"
```

## Troubleshooting

### Database Issues

```bash
# Reset database
rm gyposiitory.db  # If using SQLite
python scripts/init_db.py
```

### API Key Issues

Make sure your `.env` file has valid API keys:
- Get OpenAI key: https://platform.openai.com/api-keys
- Get Anthropic key: https://console.anthropic.com/

### Port Already in Use

Change the port in `.env`:
```env
API_PORT=8001
```

## Next Steps

- Read the [API Guide](API_GUIDE.md) for detailed endpoint documentation
- Check [CLAUDE.md](../CLAUDE.md) for project development guidelines
- Explore the [examples](../examples/) directory for more use cases

## Production Deployment

For production deployment:

1. **Security**:
   - Use strong SECRET_KEY and JWT_SECRET_KEY
   - Enable HTTPS
   - Configure CORS appropriately
   - Set DEBUG=False

2. **Database**:
   - Switch to PostgreSQL
   - Update DATABASE_URL in .env

3. **Email**:
   - Configure SendGrid or SMTP for sending payment reminders
   - Update email settings in .env

4. **Monitoring**:
   - Set up logging aggregation
   - Configure error tracking
   - Monitor API performance

5. **Scaling**:
   - Use Redis for caching
   - Set up Celery workers for background tasks
   - Deploy with Docker/Kubernetes

See the main README.md for more deployment details.
