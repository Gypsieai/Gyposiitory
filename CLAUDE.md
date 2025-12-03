# CLAUDE.md - AI Assistant Guide for Gyposiitory

This document serves as a comprehensive guide for AI assistants working with this codebase. It provides context about the project structure, development workflows, coding conventions, and best practices.

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Environment](#development-environment)
4. [Development Workflows](#development-workflows)
5. [Coding Conventions](#coding-conventions)
6. [Git Workflows](#git-workflows)
7. [Testing Guidelines](#testing-guidelines)
8. [Deployment Process](#deployment-process)
9. [AI Assistant Guidelines](#ai-assistant-guidelines)
10. [Common Tasks](#common-tasks)

---

## Project Overview

### Purpose
Gyposiitory is an AI-Powered Business Automation Platform featuring three integrated systems:

1. **Gypsie AI Chatbot** - Customizable AI chatbots for small businesses
2. **Invoice & Payment Follow-Up Automation** - Intelligent freelancer payment tracking and reminders
3. **Autonomous Contract Negotiation Agent** - AI-powered contract analysis and negotiation assistance

The platform helps small businesses and freelancers automate repetitive tasks, improve cash flow, and make better decisions using AI.

### Technology Stack
- **Language**: Python 3.11+
- **Web Framework**: FastAPI (async REST API)
- **AI/ML**: OpenAI GPT-4, Anthropic Claude
- **Database**: SQLAlchemy ORM (SQLite for dev, PostgreSQL for production)
- **Task Queue**: Celery + Redis (for scheduled tasks)
- **Email**: SendGrid / SMTP
- **Testing**: pytest, pytest-asyncio
- **Code Quality**: black, flake8, mypy

### Key Dependencies
- **fastapi** - High-performance async web framework
- **openai** - OpenAI API client for GPT models
- **anthropic** - Anthropic API client for Claude models
- **sqlalchemy** - SQL ORM and database toolkit
- **celery** - Distributed task queue for background jobs
- **pydantic** - Data validation and settings management

---

## Repository Structure

```
Gyposiitory/
├── src/
│   ├── gypsie_chatbot/         # Gypsie AI Chatbot system
│   ├── invoice_automation/     # Invoice tracking & payment automation
│   ├── contract_negotiation/   # Contract analysis & negotiation agent
│   ├── core/                   # Core utilities (config, database, AI provider)
│   └── api/                    # FastAPI application and routes
├── scripts/                    # Utility scripts (init_db.py, etc.)
├── docs/                       # Documentation (API_GUIDE.md, QUICK_START.md)
├── examples/                   # Usage examples
├── tests/                      # Test files
├── logs/                       # Application logs
├── config/                     # Configuration files
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── CLAUDE.md                  # This file - AI assistant guide
```

### Directory Purposes

- **`src/gypsie_chatbot/`** - Custom AI chatbot system with multi-tenant support
- **`src/invoice_automation/`** - Invoice tracking, payment reminders, cash flow analytics
- **`src/contract_negotiation/`** - Contract analysis, risk assessment, negotiation AI
- **`src/core/`** - Shared utilities: config management, database models, AI provider abstraction
- **`src/api/`** - FastAPI application, routes for all three systems
- **`scripts/`** - Database initialization and utility scripts
- **`docs/`** - User guides and API documentation
- **`examples/`** - Python scripts demonstrating usage of each system
- **`tests/`** - Unit and integration tests (to be added)

---

## Development Environment

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- OpenAI API key OR Anthropic API key
- SQLite (included with Python) or PostgreSQL (for production)
- Redis (optional, for background task queue)

### Initial Setup

```bash
# Navigate to repository
cd Gyposiitory

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env and add your API keys
# Required: OPENAI_API_KEY or ANTHROPIC_API_KEY, SECRET_KEY, JWT_SECRET_KEY

# Initialize database
python scripts/init_db.py

# Run the application
python main.py
```

### Environment Variables
See `.env.example` for all available configuration options. Required variables:

- **OPENAI_API_KEY** or **ANTHROPIC_API_KEY** - AI provider credentials
- **SECRET_KEY** - Application secret (min 32 characters)
- **JWT_SECRET_KEY** - JWT token secret (min 32 characters)
- **DATABASE_URL** - Database connection string (default: SQLite)
- **SMTP settings** or **SENDGRID_API_KEY** - For sending payment reminders

---

## Development Workflows

### Starting Development

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes following coding conventions**

3. **Run tests locally**
   ```bash
   # TBD
   ```

4. **Commit and push changes**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push -u origin feature/your-feature-name
   ```

### Code Review Process
<!-- Describe the code review process -->
TBD

---

## Coding Conventions

### General Principles

1. **Simplicity Over Complexity**
   - Avoid over-engineering
   - Don't add features beyond what's requested
   - Keep solutions focused and minimal

2. **Code Quality**
   - Write self-documenting code
   - Add comments only where logic isn't obvious
   - Follow DRY (Don't Repeat Yourself) principles judiciously

3. **Security**
   - Validate all external inputs
   - Avoid common vulnerabilities (XSS, SQL injection, command injection)
   - Use parameterized queries for database operations
   - Sanitize user input appropriately

### Naming Conventions
<!-- Document naming conventions for files, functions, variables, etc. -->
TBD

### File Organization
<!-- Describe how to organize code within files -->
TBD

### Error Handling
<!-- Document error handling patterns -->
TBD

---

## Git Workflows

### Branch Naming Conventions

- **Feature branches**: `feature/description`
- **Bug fixes**: `fix/description`
- **Hotfixes**: `hotfix/description`
- **Claude AI branches**: `claude/claude-md-*` (auto-generated)

### Commit Message Format

```
<type>: <short description>

<detailed description if needed>

<footer with issue references if applicable>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Example Commit Messages

```
feat: add user authentication module

Implemented JWT-based authentication with login, logout,
and token refresh functionality.

Closes #123
```

---

## Testing Guidelines

### Test Structure
<!-- Describe test organization and structure -->
TBD

### Running Tests

```bash
# Run all tests
# TBD

# Run specific test suite
# TBD

# Run with coverage
# TBD
```

### Writing Tests
<!-- Provide guidelines for writing tests -->
TBD

---

## Deployment Process

### Environments
<!-- Document different deployment environments -->
- **Development**: TBD
- **Staging**: TBD
- **Production**: TBD

### Deployment Steps
<!-- Document the deployment process -->
TBD

---

## AI Assistant Guidelines

### When Working on This Codebase

1. **Always Read Before Modifying**
   - Never propose changes to code you haven't read
   - Understand the existing implementation before suggesting modifications
   - Use Read tool to examine files before editing

2. **Use Todo Lists for Complex Tasks**
   - Break down multi-step tasks using TodoWrite tool
   - Track progress on complex implementations
   - Mark tasks complete as you finish them

3. **Security First**
   - Review code for security vulnerabilities
   - Validate inputs at system boundaries
   - Avoid command injection, XSS, SQL injection

4. **Minimal Changes**
   - Only make requested changes
   - Don't refactor code unnecessarily
   - Don't add features that weren't requested
   - Avoid backwards-compatibility hacks for unused code

5. **Testing**
   - Run existing tests before making changes
   - Add tests for new functionality
   - Ensure all tests pass before committing

### Exploration Strategy

When exploring the codebase:
- Use Task tool with subagent_type=Explore for broad understanding
- Use Grep for specific code pattern searches
- Use Glob for finding files by pattern
- Read relevant documentation files first

### Common Pitfalls to Avoid

- Don't create files unless absolutely necessary
- Don't add comments to code you didn't change
- Don't use bash commands for file operations (use Read/Edit/Write)
- Don't push to branches other than those specified
- Don't create empty commits

---

## Common Tasks

### Adding a New Feature

1. Create a feature branch
2. Use TodoWrite to plan implementation steps
3. Read relevant existing code
4. Implement the feature
5. Add/update tests
6. Update documentation
7. Commit and push changes

### Fixing a Bug

1. Reproduce the bug
2. Use TodoWrite to track investigation and fix
3. Locate the problematic code
4. Implement the fix
5. Add regression test
6. Verify fix works
7. Commit and push changes

### Refactoring Code

1. Ensure there's a clear need for refactoring
2. Read and understand the current implementation
3. Write tests if they don't exist
4. Make incremental changes
5. Run tests after each change
6. Commit logical chunks separately

### Updating Dependencies

```bash
# TBD - Add dependency update process
```

---

## Project-Specific Notes

### Known Issues
<!-- Document known issues or technical debt -->
TBD

### Future Improvements
<!-- Track planned improvements -->
TBD

### Architecture Decisions
<!-- Document important architectural decisions and rationale -->
TBD

---

## Additional Resources

### Documentation Links
<!-- Link to external documentation -->
TBD

### Related Repositories
<!-- Link to related projects -->
TBD

### Contact Information
<!-- Key contacts for questions -->
TBD

---

## Changelog

### Updates to This Document

- **2025-12-03**: Initial CLAUDE.md created as template for AI assistant guidance

---

## Notes for Updating This Document

As the project evolves, keep this document updated with:

1. **New sections** for project-specific patterns or requirements
2. **Updated examples** that reflect actual code in the repository
3. **Links to specific files** that demonstrate conventions (e.g., `src/example.ts:42`)
4. **Common errors** and their solutions
5. **Performance considerations** for critical paths
6. **Database schemas** and migration patterns
7. **API documentation** and endpoint conventions
8. **Third-party integrations** and their configuration

This document should serve as the single source of truth for AI assistants to understand how to effectively work with this codebase.
