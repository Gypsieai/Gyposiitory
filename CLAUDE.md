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
This repository serves as a comprehensive **Repository Analysis Toolkit** powered by AI. It provides a subagent-based system for analyzing codebases and generating structured documentation.

**Main Components:**
- **Repository Analyzer** (`repo_analyzer.py`): Python-based tool using subagent orchestration architecture to analyze repository structure, technology stack, dependencies, security, and more
- **Analysis Schema** (`repo_analysis_schema.json`): JSON schema defining the structure of repository analysis output
- **CLAUDE.md Guide**: Comprehensive guide for AI assistants working with this codebase
- **Documentation** (`REPO_ANALYZER_README.md`): Complete usage guide for the repository analyzer

**Key Features:**
- 11 specialized subagents for comprehensive analysis
- Zero external dependencies (Python standard library only)
- Structured JSON output with validation schema
- Actionable recommendations for improvement
- Security scanning and vulnerability detection

### Technology Stack
- **Language(s)**: Python 3.7+ (25%), Markdown (50%), JSON (25%)
- **Framework(s)**: Subagent orchestration pattern
- **Build Tool**: None required (standard Python)
- **Testing**: Recommended: pytest (not yet implemented)
- **CI/CD**: Recommended setup (not yet implemented)
- **File Naming Convention**: snake_case

### Key Dependencies
**No External Dependencies** - The analyzer uses only Python's standard library for maximum portability:
- `pathlib` - File path operations
- `json` - JSON parsing and generation
- `subprocess` - Git command execution
- `re` - Pattern matching for security scanning
- `collections` - Data structures (defaultdict)
- `datetime` - Timestamp generation

---

## Repository Structure

```
Gyposiitory/
├── .git/                           # Git repository data
├── CLAUDE.md                       # AI assistant guide (this file)
├── REPO_ANALYZER_README.md         # Repository analyzer documentation
├── repo_analyzer.py                # Main analyzer script with subagent orchestration
├── repo_analysis_schema.json       # JSON schema for analysis output
└── repo_analysis_output.json       # Analysis results (generated)
```

### Current Files

- **`CLAUDE.md`** - Comprehensive guide for AI assistants, documents project structure, conventions, and workflows
- **`repo_analyzer.py`** - Main Python script implementing 11 specialized subagents for repository analysis
- **`repo_analysis_schema.json`** - JSON schema defining the structure and validation rules for analysis output
- **`REPO_ANALYZER_README.md`** - Complete user guide for the repository analyzer tool
- **`repo_analysis_output.json`** - Generated analysis results (auto-created when running the analyzer)

### Planned Directory Structure

As the project grows, these directories may be added:

- **`/tests`** - Test files (pytest recommended)
- **`/docs`** - Additional documentation and guides
- **`/examples`** - Example repositories and analysis outputs
- **`/templates`** - Templates for CLAUDE.md and other generated files

---

## Development Environment

### Prerequisites
- **Python**: Version 3.7 or higher
- **Git**: For version control operations
- **Text Editor/IDE**: Any Python-compatible editor (VS Code, PyCharm, vim, etc.)

**No additional dependencies required** - Uses Python standard library only!

### Initial Setup

```bash
# Clone the repository
git clone <repository-url>
cd Gyposiitory

# No installation needed! Run the analyzer directly:
python3 repo_analyzer.py

# Or make it executable
chmod +x repo_analyzer.py
./repo_analyzer.py

# View help
python3 repo_analyzer.py --help
```

### Environment Variables
**No environment variables required** - The analyzer works out of the box with zero configuration.

### Quick Start Guide

1. **Analyze current repository:**
   ```bash
   python3 repo_analyzer.py
   ```

2. **Analyze specific repository:**
   ```bash
   python3 repo_analyzer.py /path/to/repository
   ```

3. **Save to custom location:**
   ```bash
   python3 repo_analyzer.py -o my_analysis.json
   ```

4. **Quick summary only:**
   ```bash
   python3 repo_analyzer.py --summary-only
   ```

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

Based on current codebase analysis:

- **Files**: `snake_case` (e.g., `repo_analyzer.py`, `repo_analysis_schema.json`)
- **Functions/Methods**: `snake_case` with leading underscore for private methods (e.g., `_structure_agent`, `orchestrate_analysis`)
- **Classes**: `PascalCase` (e.g., `SubAgentOrchestrator`)
- **Variables**: `snake_case` (e.g., `analysis_results`, `repo_path`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., not yet in use, but recommended)

### File Organization

The current Python code follows this organization pattern:

1. **Module Docstring** - Describe the file's purpose
2. **Imports** - Standard library imports (grouped logically)
3. **Classes** - Main classes with docstrings
4. **Helper Functions** - Utility functions if needed
5. **Main Entry Point** - `if __name__ == "__main__":` block

**Within Classes:**
- Public methods first (e.g., `orchestrate_analysis`)
- Private/helper methods after (e.g., `_structure_agent`, `_technology_agent`)
- Methods organized logically by function, not alphabetically

### Error Handling

Current error handling patterns:

```python
# Graceful degradation - continue on errors
try:
    # Attempt operation
    result = some_operation()
except Exception as e:
    # Log warning but continue
    print(f"   Warning: Operation failed: {e}")
```

**Principles:**
- Fail gracefully - don't crash the entire analysis if one subagent fails
- Log warnings for non-critical errors
- Use try-except blocks around I/O operations
- Provide helpful error messages to users

---

## Subagent Architecture

### Overview

This project implements a **subagent orchestration pattern** for repository analysis. The architecture separates concerns by delegating specific analysis tasks to specialized "subagents."

### Architecture Pattern

```
SubAgentOrchestrator
    ├── Structure Agent       → Analyzes directory/file structure
    ├── Technology Agent      → Detects languages, frameworks, tools
    ├── Dependency Agent      → Analyzes project dependencies
    ├── Pattern Agent         → Identifies code patterns/conventions
    ├── Entry Point Agent     → Discovers application entry points
    ├── Configuration Agent   → Catalogs configuration files
    ├── Testing Agent         → Analyzes testing infrastructure
    ├── Documentation Agent   → Evaluates documentation quality
    ├── Git Agent            → Gathers repository metadata
    ├── Security Agent       → Performs security checks
    └── Recommendation Agent → Generates improvement suggestions
```

### Key Components

**1. Orchestrator** (`SubAgentOrchestrator` class in `repo_analyzer.py:24`)
- Manages the overall analysis workflow
- Coordinates execution of all subagents
- Aggregates results into unified analysis object
- Handles errors gracefully with fallbacks

**2. Subagents** (Private methods prefixed with `_`)
- Each subagent is a specialized method (e.g., `_structure_agent`, `_technology_agent`)
- Focused on single responsibility
- Writes results to `self.analysis_results`
- Executed sequentially by orchestrator

**3. Analysis Schema** (`repo_analysis_schema.json`)
- Defines structure of output
- Enables validation and integration
- Documents all possible fields
- Ensures consistency across runs

### Adding New Subagents

To add a custom subagent:

```python
def _custom_agent(self):
    """Subagent: Description of what this agent does"""
    custom_data = {
        "field1": "value1",
        "field2": []
    }

    # Your analysis logic here
    # Access repo path: self.repo_path
    # Read files, run commands, etc.

    self.analysis_results["custom_section"] = custom_data
```

Then register it in `orchestrate_analysis` method:

```python
subagents = [
    # ... existing agents ...
    ("Custom Analysis", self._custom_agent),
]
```

### Benefits

- **Modularity**: Each agent can be developed independently
- **Testability**: Agents can be tested in isolation
- **Extensibility**: Easy to add new agents
- **Maintainability**: Clear separation of concerns
- **Scalability**: Agents could be run in parallel (future enhancement)

### Design Principles

1. **Single Responsibility**: Each agent handles one aspect of analysis
2. **Fail Gracefully**: Agent failures don't crash entire analysis
3. **Schema-Driven**: Output structure defined by JSON schema
4. **Zero Dependencies**: Only use Python standard library
5. **Self-Documenting**: Agents include docstrings describing purpose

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

### Running Repository Analysis

1. **Analyze current repository**
   ```bash
   python3 repo_analyzer.py
   ```

2. **Review generated output**
   ```bash
   cat repo_analysis_output.json
   ```

3. **Act on recommendations**
   - Review the recommendations section
   - Prioritize high-priority items
   - Implement improvements

### Adding a New Subagent

1. **Read the existing code** (`repo_analyzer.py`)
2. **Create new agent method**
   ```python
   def _myagent_agent(self):
       """Subagent: Describe purpose"""
       data = {}
       # Analysis logic
       self.analysis_results["myagent"] = data
   ```
3. **Register in orchestration**
4. **Update schema** (`repo_analysis_schema.json`)
5. **Test the new agent**
6. **Update documentation**

### Updating Dependencies

**Currently: No dependencies to update!**

This project intentionally uses only Python's standard library. If external dependencies are added in the future:

```bash
# For pip-based projects (future)
pip install -r requirements.txt --upgrade
pip freeze > requirements.txt
```

---

## Project-Specific Notes

### Known Issues

Current limitations and areas for improvement:

1. **No Test Coverage**: Tests need to be added (pytest recommended)
2. **No .gitignore**: Should add .gitignore to prevent committing analysis output
3. **No CI/CD**: Consider adding GitHub Actions for automated testing
4. **Sequential Execution**: Subagents run sequentially (could be parallelized for performance)
5. **Basic Security Scanning**: Only simple pattern matching for secrets
6. **Limited AST Analysis**: No deep code parsing or semantic analysis

### Future Improvements

Planned enhancements:

1. **Testing Suite**
   - Add pytest-based unit tests for each subagent
   - Integration tests for full analysis workflow
   - Test fixtures with example repositories

2. **Enhanced Analysis**
   - AST-based code analysis for deeper insights
   - Dependency vulnerability scanning
   - Code quality metrics (complexity, duplication)
   - License compliance checking

3. **Performance Optimization**
   - Parallel subagent execution using multiprocessing
   - Caching for repeated analyses
   - Incremental analysis (only changed files)

4. **Output Formats**
   - HTML report generation
   - Markdown summary generation
   - Integration with CLAUDE.md auto-updates
   - Excel/CSV export for metrics

5. **CI/CD Integration**
   - GitHub Actions workflow
   - Pre-commit hooks
   - Automated CLAUDE.md updates on push

6. **Configuration**
   - Config file for customizing analysis
   - Ability to enable/disable specific subagents
   - Custom patterns for project-specific detection

### Architecture Decisions

Key design decisions and their rationale:

**1. Subagent Pattern over Monolithic Analysis**
- **Decision**: Use orchestrator with specialized subagents
- **Rationale**: Better modularity, testability, and extensibility
- **Trade-off**: Slightly more code overhead, but worth it for maintainability

**2. Zero External Dependencies**
- **Decision**: Use only Python standard library
- **Rationale**: Maximum portability, no installation friction, works everywhere
- **Trade-off**: Can't use specialized parsing libraries (acceptable for current scope)

**3. JSON Schema Validation**
- **Decision**: Define strict schema for output
- **Rationale**: Enables validation, integration, and serves as documentation
- **Trade-off**: Need to update schema when adding fields

**4. Sequential over Parallel Execution**
- **Decision**: Run subagents sequentially in initial version
- **Rationale**: Simpler implementation, easier debugging
- **Trade-off**: Slower for large repos (can be optimized later)

**5. Graceful Degradation**
- **Decision**: Continue analysis even if individual subagents fail
- **Rationale**: Partial results better than no results
- **Trade-off**: Might miss some issues if agents fail silently (mitigated by logging)

---

## Additional Resources

### Documentation Links

- **REPO_ANALYZER_README.md**: Complete usage guide for the repository analyzer
- **repo_analysis_schema.json**: JSON schema defining the analysis output structure
- **Python Documentation**: https://docs.python.org/3/library/ (for standard library reference)
- **JSON Schema Documentation**: https://json-schema.org/understanding-json-schema/

### Related Repositories

This repository is a standalone toolkit, but the concepts can be applied to:
- Code analysis tools
- Repository documentation generators
- CI/CD quality gates
- Onboarding automation

### Contact Information

This is an AI-assisted project. For questions or issues:
- Review the documentation in this repository
- Check the generated analysis output
- Refer to inline code comments

---

## Changelog

### Updates to This Document

- **2025-12-03 (Initial)**: Created comprehensive CLAUDE.md template for AI assistant guidance
- **2025-12-03 (Major Update)**: Populated with actual repository analysis results
  - Added complete project overview with purpose and features
  - Documented technology stack (Python, Markdown, JSON)
  - Updated repository structure with all current files
  - Added detailed development environment setup
  - Documented naming conventions (snake_case files, PascalCase classes)
  - Added comprehensive Subagent Architecture section
  - Documented error handling patterns
  - Added project-specific tasks (running analysis, adding subagents)
  - Listed known issues and future improvements
  - Documented architecture decisions and rationale
  - Updated additional resources with relevant links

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
