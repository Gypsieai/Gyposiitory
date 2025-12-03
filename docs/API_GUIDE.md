# API Usage Guide

This guide provides comprehensive examples for using the Gyposiitory API.

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

(To be implemented - currently open for development)

## API Endpoints

### 1. Business Management

#### Create a Business

```bash
curl -X POST "http://localhost:8000/api/v1/businesses/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Freelance Business",
    "email": "contact@myfreelance.com",
    "phone": "+1-555-0123",
    "industry": "Web Development"
  }'
```

#### Get Business

```bash
curl "http://localhost:8000/api/v1/businesses/1"
```

### 2. Gypsie AI Chatbot

#### Create a Chatbot

```bash
curl -X POST "http://localhost:8000/api/v1/chatbot/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "name": "My Business Assistant",
    "system_prompt": "You are a helpful AI assistant for my business.",
    "knowledge_base": {
      "services": ["Web Design", "SEO", "Consulting"],
      "pricing": "Starting at $500/project",
      "hours": "Mon-Fri 9AM-5PM"
    },
    "personality": "friendly",
    "temperature": 0.7
  }'
```

#### Chat with Bot

```bash
curl -X POST "http://localhost:8000/api/v1/chatbot/1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What services do you offer?",
    "session_id": "user-session-123"
  }'
```

**Response:**
```json
{
  "response": "We offer Web Design, SEO, and Consulting services...",
  "session_id": "user-session-123",
  "conversation_id": 1
}
```

#### Update Knowledge Base

```bash
curl -X PUT "http://localhost:8000/api/v1/chatbot/1/knowledge" \
  -H "Content-Type: application/json" \
  -d '{
    "services": ["Web Design", "SEO", "Consulting", "E-commerce"],
    "pricing": "Starting at $500/project",
    "hours": "Mon-Fri 9AM-5PM",
    "new_feature": "Now offering 24/7 support"
  }'
```

### 3. Invoice Automation

#### Create an Invoice

```bash
curl -X POST "http://localhost:8000/api/v1/invoices/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "invoice_number": "INV-2025-001",
    "client_name": "Acme Corp",
    "client_email": "billing@acmecorp.com",
    "amount": 2500.00,
    "currency": "USD",
    "issue_date": "2025-12-01T00:00:00",
    "due_date": "2025-12-31T00:00:00",
    "description": "Website redesign project",
    "payment_terms": "Net 30"
  }'
```

#### List Invoices

```bash
# All invoices
curl "http://localhost:8000/api/v1/invoices/"

# Filter by business
curl "http://localhost:8000/api/v1/invoices/?business_id=1"

# Filter by status
curl "http://localhost:8000/api/v1/invoices/?status=pending"

# Get overdue invoices
curl "http://localhost:8000/api/v1/invoices/overdue/list"
```

#### Send Payment Reminder

```bash
curl -X POST "http://localhost:8000/api/v1/invoices/1/send-reminder"
```

**Response:**
```json
{
  "invoice_id": 1,
  "invoice_number": "INV-2025-001",
  "message": "Subject: Payment Reminder: Invoice INV-2025-001\n\nDear Acme Corp...",
  "sent_at": "2025-12-03T10:30:00"
}
```

#### Mark Invoice as Paid

```bash
curl -X POST "http://localhost:8000/api/v1/invoices/1/mark-paid"
```

#### Get Analytics

```bash
# Get 30-day cash flow insights
curl "http://localhost:8000/api/v1/invoices/analytics/1?days=30"
```

**Response:**
```json
{
  "period_days": 30,
  "total_invoiced": 15000.00,
  "total_paid": 10000.00,
  "total_pending": 3000.00,
  "total_overdue": 2000.00,
  "collection_rate": 66.67,
  "average_payment_time_days": 18.5,
  "invoice_count": 12
}
```

#### Process All Pending Reminders

```bash
# This would typically be run as a scheduled task
curl -X POST "http://localhost:8000/api/v1/invoices/process-reminders"
```

### 4. Contract Negotiation

#### Create and Analyze Contract

```bash
curl -X POST "http://localhost:8000/api/v1/contracts/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": 1,
    "title": "Website Development Agreement",
    "contract_type": "service_agreement",
    "parties": ["My Freelance Business", "Acme Corp"],
    "content": "This Service Agreement is entered into on December 1, 2025...\n\n1. Scope of Work\nThe Contractor shall provide web development services...\n\n2. Payment Terms\nClient agrees to pay $5,000 upon completion..."
  }'
```

**Response:**
```json
{
  "id": 1,
  "business_id": 1,
  "title": "Website Development Agreement",
  "contract_type": "service_agreement",
  "status": "draft",
  "risk_score": 0.35,
  "analysis_summary": "Overall Risk: Medium\n\nKey Concerns:\n- Payment terms lack milestone structure..."
}
```

#### Submit Negotiation Proposal

```bash
curl -X POST "http://localhost:8000/api/v1/contracts/1/negotiate" \
  -H "Content-Type: application/json" \
  -d '{
    "party": "Acme Corp",
    "proposal": "We would like to propose changing the payment terms to 50% upfront and 50% upon completion, instead of full payment at the end.",
    "negotiation_goals": [
      "Protect cash flow",
      "Ensure fair payment structure",
      "Maintain good client relationship"
    ]
  }'
```

**Response:**
```json
{
  "id": 1,
  "contract_id": 1,
  "round_number": 1,
  "party": "Acme Corp",
  "proposal": "We would like to propose...",
  "ai_analysis": "This proposal is generally favorable...",
  "ai_response": "Thank you for your proposal. We appreciate the suggestion regarding payment terms. A 50/50 split is reasonable...",
  "status": "proposed"
}
```

#### Get All Negotiations for Contract

```bash
curl "http://localhost:8000/api/v1/contracts/1/negotiations"
```

#### Accept a Proposal

```bash
curl -X POST "http://localhost:8000/api/v1/contracts/negotiations/1/accept"
```

#### Reject a Proposal

```bash
curl -X POST "http://localhost:8000/api/v1/contracts/negotiations/1/reject" \
  -H "Content-Type: application/json" \
  -d '{
    "reason": "Payment terms don'\''t align with our cash flow requirements"
  }'
```

#### Get Negotiation Metrics

```bash
curl "http://localhost:8000/api/v1/contracts/1/metrics"
```

**Response:**
```json
{
  "total_rounds": 3,
  "status": "finalized",
  "risk_score": 0.25,
  "duration_days": 5,
  "accepted_proposals": 2,
  "rejected_proposals": 1
}
```

## Workflow Examples

### Complete Chatbot Workflow

```bash
# 1. Create a business
BUSINESS_ID=$(curl -X POST "http://localhost:8000/api/v1/businesses/" \
  -H "Content-Type: application/json" \
  -d '{"name":"TechCo","email":"hello@techco.com","industry":"Software"}' \
  | jq -r '.id')

# 2. Create a chatbot
CHATBOT_ID=$(curl -X POST "http://localhost:8000/api/v1/chatbot/" \
  -H "Content-Type: application/json" \
  -d "{\"business_id\":$BUSINESS_ID,\"name\":\"TechCo Assistant\",\"personality\":\"professional\"}" \
  | jq -r '.id')

# 3. Chat with the bot
curl -X POST "http://localhost:8000/api/v1/chatbot/$CHATBOT_ID/chat" \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello! What can you help me with?"}'
```

### Invoice Management Workflow

```bash
# 1. Create invoice
INVOICE_ID=$(curl -X POST "http://localhost:8000/api/v1/invoices/" \
  -H "Content-Type: application/json" \
  -d '{
    "business_id":1,
    "invoice_number":"INV-001",
    "client_name":"Client ABC",
    "client_email":"client@abc.com",
    "amount":1500,
    "issue_date":"2025-12-01T00:00:00",
    "due_date":"2025-12-15T00:00:00"
  }' | jq -r '.id')

# 2. Send reminder
curl -X POST "http://localhost:8000/api/v1/invoices/$INVOICE_ID/send-reminder"

# 3. Mark as paid
curl -X POST "http://localhost:8000/api/v1/invoices/$INVOICE_ID/mark-paid"

# 4. Get analytics
curl "http://localhost:8000/api/v1/invoices/analytics/1"
```

## Error Responses

All endpoints return standard HTTP status codes:

- `200 OK` - Successful request
- `201 Created` - Resource created successfully
- `400 Bad Request` - Invalid input
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

Error response format:
```json
{
  "detail": "Error message description"
}
```

## Rate Limiting

(To be implemented in production)

## Support

For issues or questions, please check the main README.md or open an issue on GitHub.
