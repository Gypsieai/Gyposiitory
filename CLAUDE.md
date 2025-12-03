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
<!-- Describe the main purpose and goals of this project -->
This repository is currently in its initial setup phase.

### Technology Stack
<!-- List the main technologies, frameworks, and tools used -->
- **Language(s)**: Python (50.0%)
- **Framework(s)**: None currently
- **Build Tool**: None currently
- **Testing**: None currently (recommended to add)
- **CI/CD**: None currently

### Repository Analysis Tools
- **repo_analyzer.py**: Automated repository analysis tool using subagent architecture
- **repo_analysis_schema.json**: JSON schema for structured repository analysis

### Key Dependencies
<!-- List critical dependencies and their purposes -->
TBD

---

## Repository Structure

```
Gyposiitory/
├── .git/                          # Git repository data
├── CLAUDE.md                      # This file - AI assistant guide
├── repo_analyzer.py               # Repository analysis tool (Python)
├── repo_analysis_schema.json     # JSON schema for repository analysis
└── repository_analysis.json      # Latest repository analysis results
```

### Current Repository Statistics
- **Total Files**: 3 (excluding .git)
- **Total Directories**: 0
- **Languages**: Python (50%), Markdown (documentation)
- **Branch**: claude/write-claude-md-01EqKewLuD47DfCQcJwNN61J

### Directory Purposes

As the project grows, document each major directory here:

- **`/src`** - Source code
- **`/tests`** - Test files
- **`/docs`** - Documentation
- **`/config`** - Configuration files
- **`/scripts`** - Build and utility scripts

---

## Development Environment

### Prerequisites
<!-- List required software and versions -->
- Python 3.6+ (for repository analyzer tool)
- Git

### Initial Setup

```bash
# Clone the repository
git clone <repository-url>
cd Gyposiitory

# Install dependencies
# TBD

# Setup environment
# TBD
```

### Environment Variables
<!-- Document required environment variables -->
TBD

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

## Repository Analyzer Tool

### Overview

The `repo_analyzer.py` script provides automated analysis of this repository using a subagent architecture. It analyzes:

- Repository structure and file organization
- Technology stack and programming languages
- Dependencies and package management
- Code patterns and architectural style
- Entry points and configuration
- Testing setup and coverage
- Documentation completeness
- Git repository information
- Security considerations
- Actionable recommendations

### Running the Analyzer

```bash
# Analyze current directory
python3 repo_analyzer.py .

# Analyze specific directory
python3 repo_analyzer.py /path/to/repo
```

### Output

The analyzer generates:
- `repository_analysis.json`: Complete structured analysis following the schema defined in `repo_analysis_schema.json`
- Console summary with key metrics

### Subagent Architecture

The analyzer uses 11 specialized subagents:
1. **Metadata Analyzer**: Basic repository information
2. **Structure Analyzer**: Directory and file organization
3. **Technology Stack Analyzer**: Language and framework detection
4. **Dependencies Analyzer**: Package management and dependencies
5. **Code Patterns Analyzer**: Architecture and design patterns
6. **Entry Points Analyzer**: Application entry points
7. **Configuration Analyzer**: Config files and settings
8. **Testing Analyzer**: Test setup and coverage
9. **Documentation Analyzer**: Documentation completeness
10. **Git Info Analyzer**: Repository history and branches
11. **Security Analyzer**: Security considerations
12. **Recommendations Generator**: Actionable improvements

### Latest Analysis Results

Based on the most recent analysis:
- No README.md file (high priority recommendation)
- No test coverage (high priority recommendation)
- No .gitignore file (medium priority recommendation)
- No dependency management file (medium priority recommendation)

---

## Changelog

### Updates to This Document

- **2025-12-03**: Initial CLAUDE.md created as template for AI assistant guidance
- **2025-12-03**: Added repository analyzer tool with subagent architecture
- **2025-12-03**: Updated Technology Stack section with Python and analyzer tools
- **2025-12-03**: Updated Repository Structure with current files and statistics
- **2025-12-03**: Added Repository Analyzer Tool section with usage documentation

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
