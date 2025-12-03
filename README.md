# Gyposiitory

A repository with an automated repository analysis system using subagent architecture.

## Overview

This project provides tools for automated repository analysis and structure documentation. The main component is a Python-based repository analyzer that uses a multi-subagent architecture to comprehensively analyze codebases.

## Features

- **Automated Repository Analysis**: Comprehensive analysis of repository structure, dependencies, and patterns
- **Subagent Architecture**: 11 specialized analysis agents working in concert
- **Structured Output**: JSON-formatted results following a well-defined schema
- **Actionable Recommendations**: Automated suggestions for repository improvements
- **Multi-Language Support**: Detects and analyzes various programming languages

## Repository Structure

```
Gyposiitory/
├── CLAUDE.md                      # AI assistant guide and documentation
├── repo_analyzer.py               # Main repository analysis tool
├── repo_analysis_schema.json     # JSON schema for structured analysis
├── repository_analysis.json      # Latest analysis results
└── README.md                      # This file
```

## Getting Started

### Prerequisites

- Python 3.6 or higher
- Git

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Gyposiitory
```

### Usage

Run the repository analyzer on any directory:

```bash
# Analyze current directory
python3 repo_analyzer.py .

# Analyze a specific directory
python3 repo_analyzer.py /path/to/repository
```

The analyzer will:
1. Scan the repository structure
2. Analyze technology stack and dependencies
3. Evaluate code patterns and organization
4. Check documentation and testing setup
5. Generate actionable recommendations
6. Output results to `repository_analysis.json`

## Repository Analyzer

### Subagent Architecture

The analyzer uses 11 specialized subagents, each responsible for a specific aspect of repository analysis:

1. **Metadata Analyzer** - Basic repository information
2. **Structure Analyzer** - Directory and file organization
3. **Technology Stack Analyzer** - Language and framework detection
4. **Dependencies Analyzer** - Package management analysis
5. **Code Patterns Analyzer** - Architecture and design patterns
6. **Entry Points Analyzer** - Application entry points
7. **Configuration Analyzer** - Config files and settings
8. **Testing Analyzer** - Test setup and coverage
9. **Documentation Analyzer** - Documentation completeness
10. **Git Info Analyzer** - Repository history and branches
11. **Security Analyzer** - Security considerations
12. **Recommendations Generator** - Actionable improvements

### Analysis Schema

The analysis output follows a comprehensive JSON schema defined in `repo_analysis_schema.json`, which includes:

- Repository metadata
- Structural information
- Technology stack details
- Dependency information
- Code patterns and conventions
- Testing and documentation status
- Security considerations
- Recommendations for improvement

### Example Output

```json
{
  "metadata": {
    "repository_name": "ExampleRepo",
    "analysis_date": "2025-12-03T12:00:00",
    "analyzer_version": "1.0.0"
  },
  "structure": {
    "total_files": 42,
    "total_directories": 8,
    "file_types": { ".py": { "count": 15 } }
  },
  "recommendations": [
    {
      "category": "testing",
      "priority": "high",
      "recommendation": "Add test coverage",
      "rationale": "Tests ensure code quality"
    }
  ]
}
```

## AI Assistant Integration

This repository includes `CLAUDE.md`, a comprehensive guide for AI assistants working with the codebase. It provides:

- Project context and structure
- Development workflows and conventions
- Coding standards and best practices
- Git workflows and commit message formats
- Testing and deployment guidelines
- Common tasks and troubleshooting

## Technology Stack

- **Primary Language**: Python 3.x
- **Data Format**: JSON
- **Version Control**: Git

## Documentation

- **CLAUDE.md**: Comprehensive AI assistant guide
- **README.md**: This file - project overview
- **repo_analysis_schema.json**: Schema documentation for analysis output

## Contributing

When contributing to this repository:

1. Follow the guidelines in `CLAUDE.md`
2. Run the analyzer before committing major changes
3. Update documentation to reflect changes
4. Write clear, descriptive commit messages

## Recommendations

Based on the latest analysis, the following improvements are recommended:

- ✅ README.md file created (completed)
- ⚠️  Add test coverage (high priority)
- ⚠️  Add .gitignore file (medium priority)
- ⚠️  Add dependency management file (medium priority)

## Future Enhancements

Potential improvements for the analyzer:

- Add support for more programming languages
- Implement code quality metrics
- Add complexity analysis
- Generate visual dependency graphs
- Integration with CI/CD pipelines
- Real-time analysis during development

## License

TBD

## Contact

TBD

## Acknowledgments

Built with a multi-subagent architecture for comprehensive repository analysis.

---

**Last Updated**: 2025-12-03
**Version**: 1.0.0
