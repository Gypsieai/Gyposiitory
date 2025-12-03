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
- **Language(s)**: TBD
- **Framework(s)**: TBD
- **Build Tool**: TBD
- **Testing**: TBD
- **CI/CD**: TBD

### Key Dependencies
<!-- List critical dependencies and their purposes -->
TBD

---

## Repository Structure

```
Gyposiitory/
├── .git/                 # Git repository data
├── terminal-setup/       # Terminal environment configuration
│   ├── config/          # Shell configuration files
│   ├── scripts/         # Setup and utility scripts
│   ├── setup.sh         # Main setup script
│   └── README.md        # Terminal setup documentation
└── CLAUDE.md            # This file - AI assistant guide
```

### Directory Purposes

- **`/terminal-setup`** - Terminal environment setup scripts and configurations
  - See [terminal-setup/README.md](terminal-setup/README.md) for details
- **`/src`** - Source code (to be added)
- **`/tests`** - Test files (to be added)
- **`/docs`** - Documentation (to be added)
- **`/config`** - Configuration files (to be added)
- **`/scripts`** - Build and utility scripts (to be added)

---

## Development Environment

### Prerequisites

- **Shell**: Bash 4.0+ or Zsh 5.0+
- **Git**: Latest version recommended
- **Curl/Wget**: For downloading tools
- **Sudo Access**: For optional tool installation

### Initial Setup

```bash
# Clone the repository
git clone <repository-url>
cd Gyposiitory

# Setup terminal environment (recommended first step)
cd terminal-setup
./setup.sh

# Activate the configuration
source ~/.bashrc  # or source ~/.zshrc for Zsh users

# Optional: Install development tools
./setup.sh --full

# Return to project root
cd ..
```

### Terminal Environment Setup

The repository includes a comprehensive terminal environment configuration system. This setup provides:

- **Enhanced Shell**: Customized Bash/Zsh with Git-aware prompts
- **Useful Aliases**: Shortcuts for common Git, Docker, and development tasks
- **Helper Functions**: Utilities like `mkcd`, `extract`, `killport`, etc.
- **Git Configuration**: Optimized settings and aliases
- **Development Tools**: Optional installation of modern CLI tools

**Quick Start:**
```bash
cd terminal-setup
./setup.sh              # Basic configuration
./setup.sh --full       # Full setup with tools
```

**Learn More:**
- Full documentation: [terminal-setup/README.md](terminal-setup/README.md)
- Type `dev-info` after setup to see available commands

### Environment Variables

The terminal setup configures several environment variables in `terminal-setup/config/env.sh`:

- `GYPOSIITORY_ROOT` - Project root directory
- `DEV_ENV` - Development environment (development/staging/production)
- `EDITOR` - Default text editor (vim)
- Language-specific variables (NODE_ENV, PYTHONUNBUFFERED, etc.)

**Custom Variables:**
Add your custom environment variables to `terminal-setup/config/env.sh`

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

### Setting Up Terminal Environment

**For New Team Members:**

1. Clone the repository and navigate to terminal-setup
2. Run the setup script: `./setup.sh`
3. Reload your shell: `source ~/.bashrc` or restart terminal
4. Type `dev-info` to see available commands

**For Full Development Setup:**

1. Run full setup: `./setup.sh --full`
2. This installs modern CLI tools (ripgrep, fd, bat, etc.)
3. Configures Git with optimized settings
4. Sets up development environment variables

**Customizing Your Environment:**

1. Edit `terminal-setup/config/aliases.sh` for custom aliases
2. Edit `terminal-setup/config/functions.sh` for custom functions
3. Edit `terminal-setup/config/env.sh` for environment variables
4. Reload shell to apply changes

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
- **2025-12-03**: Added comprehensive terminal environment setup system with shell configurations, aliases, functions, and development tools installation scripts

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
