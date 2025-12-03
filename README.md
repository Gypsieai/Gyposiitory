# Gyposiitory - AI-Powered Repository Analysis Toolkit

A sophisticated repository analysis system that uses subagent orchestration to comprehensively analyze codebases and generate structured documentation.

## Overview

Gyposiitory is a **zero-dependency Python tool** that analyzes repositories using an innovative subagent architecture. It examines your codebase from multiple angles and produces actionable insights in a structured JSON format.

### Key Features

- **11 Specialized Subagents** - Each focused on a specific aspect of analysis
- **Zero Dependencies** - Uses only Python standard library
- **Structured Output** - JSON schema-validated results
- **Security Scanning** - Basic vulnerability and secret detection
- **Actionable Recommendations** - Prioritized suggestions for improvement
- **Self-Documenting** - Automatically generates comprehensive analysis

## Quick Start

```bash
# Analyze current directory
python3 repo_analyzer.py

# Analyze specific repository
python3 repo_analyzer.py /path/to/repository

# Save to custom location
python3 repo_analyzer.py -o analysis.json

# Print summary only
python3 repo_analyzer.py --summary-only
```

## What It Analyzes

The analyzer uses 11 specialized subagents:

1. **Structure Agent** - Directory hierarchy and file organization
2. **Technology Agent** - Languages, frameworks, and build tools
3. **Dependency Agent** - Project dependencies and package files
4. **Pattern Agent** - Code patterns and naming conventions
5. **Entry Point Agent** - Application entry points and main files
6. **Configuration Agent** - Config files and environment variables
7. **Testing Agent** - Test infrastructure and frameworks
8. **Documentation Agent** - README, docs, and API documentation
9. **Git Agent** - Repository metadata and commit history
10. **Security Agent** - Vulnerability scanning and secret detection
11. **Recommendation Agent** - Actionable improvement suggestions

## Example Output

```
============================================================
REPOSITORY ANALYSIS SUMMARY
============================================================

📦 Repository: my-project
📅 Analyzed: 2025-12-03T10:30:00
📍 Path: /path/to/my-project

📁 Structure:
   Files: 156
   Directories: 23
   Root Directories: 8

💻 Technology Stack:
   Languages: TypeScript, JavaScript, Python
   Frameworks: React, Node.js, Express
   Build Tools: Webpack, npm

🧪 Testing:
   Test Files: 45
   Frameworks: Jest, pytest

💡 Recommendations (5):
   [HIGH] Add test coverage for new modules
   [MEDIUM] Set up CI/CD pipeline
   [LOW] Create API documentation

============================================================
```

## Architecture

Gyposiitory implements a **subagent orchestration pattern**:

```
SubAgentOrchestrator
├── Coordinates all subagents
├── Aggregates results
└── Generates recommendations
    ├── Structure Agent
    ├── Technology Agent
    ├── Dependency Agent
    ├── Pattern Agent
    ├── Entry Point Agent
    ├── Configuration Agent
    ├── Testing Agent
    ├── Documentation Agent
    ├── Git Agent
    ├── Security Agent
    └── Recommendation Agent
```

### Why Subagents?

- **Modularity** - Each agent is independently developed and tested
- **Extensibility** - Easy to add new analysis capabilities
- **Maintainability** - Clear separation of concerns
- **Reliability** - Failures in one agent don't affect others

## Installation

**No installation required!** Just Python 3.7+

```bash
# Clone the repository
git clone <repository-url>
cd Gyposiitory

# Run immediately
python3 repo_analyzer.py
```

## Usage

### Basic Analysis

```bash
# Analyze current directory
python3 repo_analyzer.py

# Analyze specific directory
python3 repo_analyzer.py ~/projects/my-app
```

### Custom Output

```bash
# Save to specific file
python3 repo_analyzer.py -o my_analysis.json

# Summary only (no JSON file)
python3 repo_analyzer.py --summary-only
```

### Integration with CI/CD

```yaml
# GitHub Actions example
- name: Analyze Repository
  run: python3 repo_analyzer.py -o analysis.json

- name: Upload Analysis
  uses: actions/upload-artifact@v2
  with:
    name: repo-analysis
    path: analysis.json
```

## Output Format

The analyzer generates a structured JSON file with the following sections:

- `metadata` - Repository name, date, analyzer version
- `structure` - File/directory organization
- `technology_stack` - Languages, frameworks, tools
- `dependencies` - Package files and dependencies
- `code_patterns` - Architecture style and conventions
- `entry_points` - Application entry points
- `configuration` - Config files and env variables
- `testing` - Test infrastructure
- `documentation` - Docs quality assessment
- `git_info` - Repository metadata
- `security` - Security scan results
- `recommendations` - Prioritized suggestions

See `repo_analysis_schema.json` for the complete schema.

## Supported Technologies

### Languages
Python, JavaScript, TypeScript, Java, Go, Rust, C++, C, Ruby, PHP, Swift, Kotlin, Scala, Shell, and more

### Package Managers
npm, yarn, pnpm, pip, pipenv, poetry, cargo, go modules, Maven, Gradle

### Build Tools
Webpack, Vite, Make, CMake, Gradle, Maven, ESLint, Docker, Rollup

### Testing Frameworks
Jest, Vitest, pytest, Mocha, Karma, Jasmine, unittest, JUnit

## Extending the Analyzer

Add custom subagents to analyze project-specific aspects:

```python
def _custom_agent(self):
    """Subagent: Your custom analysis"""
    custom_data = {
        "metric": "value"
    }
    # Your analysis logic
    self.analysis_results["custom_section"] = custom_data

# Register in orchestrate_analysis()
subagents = [
    # ... existing agents ...
    ("Custom Analysis", self._custom_agent),
]
```

## For AI Assistants

If you're an AI assistant working with this codebase, see **CLAUDE.md** for comprehensive guidance on:

- Project structure and architecture
- Development workflows
- Coding conventions
- Common tasks and patterns
- How to add new features

## Documentation

- **README.md** (this file) - Project overview and quick start
- **CLAUDE.md** - Comprehensive AI assistant guide
- **REPO_ANALYZER_README.md** - Detailed analyzer usage guide
- **repo_analysis_schema.json** - Output schema definition

## Roadmap

### v1.0 (Current)
- ✅ 11 specialized subagents
- ✅ Zero-dependency implementation
- ✅ JSON schema-validated output
- ✅ Basic security scanning
- ✅ Recommendation engine

### v2.0 (Planned)
- ⬜ Parallel subagent execution
- ⬜ AST-based code analysis
- ⬜ HTML report generation
- ⬜ Vulnerability database integration
- ⬜ Code quality metrics

### v3.0 (Future)
- ⬜ Plugin system for custom subagents
- ⬜ Interactive TUI interface
- ⬜ Incremental analysis
- ⬜ Multi-repository analysis
- ⬜ CLAUDE.md auto-update integration

## Contributing

Contributions welcome! Areas of interest:

- Adding support for more languages/frameworks
- Enhancing security scanning
- Improving pattern detection
- Adding new subagents
- Writing tests (pytest)

## Design Principles

1. **Zero Dependencies** - Maximum portability
2. **Fail Gracefully** - Partial results > no results
3. **Schema-Driven** - Structured, validated output
4. **Self-Documenting** - Code and output explain themselves
5. **Extensible** - Easy to add new capabilities

## License

[Specify your license here]

## Credits

Built with ❤️ using AI-assisted development and subagent orchestration patterns.

---

**Need Help?**
- Check `REPO_ANALYZER_README.md` for detailed usage
- Review `CLAUDE.md` for development guidelines
- Examine `repo_analysis_schema.json` for output structure

**Quick Links:**
- [Analyzer Documentation](REPO_ANALYZER_README.md)
- [AI Assistant Guide](CLAUDE.md)
- [Schema Reference](repo_analysis_schema.json)
