# Repository Analyzer - Subagent Architecture

A sophisticated repository analysis tool that uses a subagent-based architecture to comprehensively analyze codebases and generate structured insights.

## Overview

This tool orchestrates multiple specialized "subagents" - each responsible for analyzing a specific aspect of a repository:

- **Structure Agent**: Maps directory structure and file organization
- **Technology Agent**: Detects languages, frameworks, and tools
- **Dependency Agent**: Analyzes project dependencies
- **Pattern Agent**: Identifies code patterns and conventions
- **Entry Point Agent**: Discovers application entry points
- **Configuration Agent**: Catalogs configuration files
- **Testing Agent**: Analyzes testing infrastructure
- **Documentation Agent**: Evaluates documentation quality
- **Git Agent**: Gathers repository metadata
- **Security Agent**: Performs basic security checks
- **Recommendation Agent**: Generates actionable recommendations

## Features

✨ **Comprehensive Analysis**: 11 specialized subagents cover all aspects of your codebase

🔍 **Smart Detection**: Automatically detects languages, frameworks, build tools, and testing frameworks

📊 **Structured Output**: Results follow a well-defined JSON schema for easy integration

🎯 **Actionable Insights**: Provides prioritized recommendations for improvement

🔒 **Security Aware**: Detects potential security issues like hardcoded secrets

📈 **Scalable**: Works with repositories of any size

## Installation

No installation required! Just ensure you have Python 3.7+ installed.

## Usage

### Basic Usage

Analyze current directory:
```bash
python3 repo_analyzer.py
```

Analyze specific repository:
```bash
python3 repo_analyzer.py /path/to/repository
```

### Options

```bash
# Specify output file
python3 repo_analyzer.py -o analysis.json

# Print summary only (don't save JSON)
python3 repo_analyzer.py --summary-only

# Analyze and save to specific location
python3 repo_analyzer.py /path/to/repo -o /path/to/output.json
```

### Get Help

```bash
python3 repo_analyzer.py --help
```

## Output

The analyzer produces two types of output:

### 1. JSON Analysis File

A comprehensive JSON file (`repo_analysis_output.json` by default) containing:

```json
{
  "metadata": { ... },
  "structure": { ... },
  "technology_stack": { ... },
  "dependencies": { ... },
  "code_patterns": { ... },
  "entry_points": [ ... ],
  "configuration": { ... },
  "testing": { ... },
  "documentation": { ... },
  "git_info": { ... },
  "security": { ... },
  "recommendations": [ ... ]
}
```

See `repo_analysis_schema.json` for the complete schema definition.

### 2. Terminal Summary

A human-readable summary printed to the console:

```
============================================================
REPOSITORY ANALYSIS SUMMARY
============================================================

📦 Repository: my-project
📅 Analyzed: 2025-12-03T10:30:00
📍 Path: /path/to/my-project

📁 Structure:
   Files: 42
   Directories: 8
   Root Directories: 5

💻 Technology Stack:
   Languages: JavaScript, TypeScript, Python
   Frameworks: React, Node.js
   Build Tools: Webpack, npm

🧪 Testing:
   Test Files: 15
   Frameworks: Jest

💡 Recommendations (3):
   [HIGH] Add test coverage
   [MEDIUM] Set up CI/CD pipeline
   [LOW] Create a docs/ directory

============================================================
```

## Schema

The analysis follows a strict JSON schema defined in `repo_analysis_schema.json`. This ensures:

- **Consistency**: All analyses follow the same structure
- **Validation**: Output can be validated against the schema
- **Integration**: Easy to integrate with other tools
- **Documentation**: Schema serves as documentation

## Subagent Architecture

The tool uses a **subagent orchestration pattern** where:

1. **Orchestrator** (`SubAgentOrchestrator`) manages the overall analysis workflow
2. **Subagents** are specialized methods that focus on specific analysis tasks
3. **Results** are aggregated into a unified analysis object
4. **Recommendations** are generated based on the complete analysis

### Benefits of Subagent Architecture

- **Modularity**: Each subagent can be developed and tested independently
- **Scalability**: New subagents can be added without affecting existing ones
- **Maintainability**: Clear separation of concerns
- **Flexibility**: Subagents can be run selectively or in parallel
- **Extensibility**: Easy to extend with custom subagents

## Examples

### Example 1: Analyze a Node.js Project

```bash
python3 repo_analyzer.py ~/projects/my-node-app
```

Output includes:
- Detected package.json and dependencies
- Identified npm as package manager
- Found entry points (main, scripts)
- Detected testing framework (Jest, Mocha, etc.)
- Listed configuration files

### Example 2: Analyze a Python Project

```bash
python3 repo_analyzer.py ~/projects/my-python-app --summary-only
```

Output includes:
- Detected requirements.txt or pyproject.toml
- Identified pip/poetry as package manager
- Found main.py or __main__.py entry points
- Detected pytest or unittest
- Listed virtual environment files

### Example 3: Security Scan

```bash
python3 repo_analyzer.py ~/projects/legacy-code -o security_audit.json
```

The security subagent will:
- Scan for hardcoded secrets
- Check for security-related files
- Identify potential vulnerabilities
- Generate security recommendations

## Integration with AI Assistants

This tool is designed to work seamlessly with AI assistants like Claude. The structured output can be used to:

1. **Update CLAUDE.md**: Populate the project guide with actual structure
2. **Generate Documentation**: Create comprehensive project documentation
3. **Code Review**: Identify areas needing attention
4. **Onboarding**: Help new developers understand the codebase
5. **Refactoring**: Plan and track refactoring efforts

## Extending the Analyzer

### Adding a New Subagent

```python
def _custom_agent(self):
    """Subagent: Your custom analysis"""
    custom_data = {
        "custom_field": "custom_value"
    }

    # Your analysis logic here

    self.analysis_results["custom_section"] = custom_data
```

Then add it to the orchestration:

```python
subagents = [
    # ... existing agents ...
    ("Custom Analysis", self._custom_agent),
]
```

### Customizing Recommendations

Modify `_recommendation_agent()` to add your own recommendation logic based on the analysis results.

## Supported Technologies

### Languages
Python, JavaScript, TypeScript, Java, Go, Rust, C++, C, Ruby, PHP, Swift, Kotlin, Scala, Shell

### Package Managers
npm, yarn, pnpm, pip, pipenv, poetry, cargo, go modules, Maven, Gradle

### Build Tools
Webpack, Vite, Make, CMake, Gradle, Maven, ESLint, Docker

### Testing Frameworks
Jest, Vitest, pytest, Mocha, Karma, Jasmine, unittest

### Frameworks
Node.js, React, TypeScript, Rust, Go, Java (and more detected from dependencies)

## Limitations

- **Static Analysis Only**: Doesn't run code or tests
- **Pattern Matching**: Detection based on file patterns and naming conventions
- **Limited Secret Detection**: Basic pattern matching for common secrets
- **No Deep Code Analysis**: Doesn't parse ASTs or analyze code semantics

## Best Practices

1. **Run Regularly**: Analyze your repository after major changes
2. **Act on Recommendations**: Use the recommendations to improve your codebase
3. **Version Control**: Commit analysis results to track changes over time
4. **CI Integration**: Run as part of your CI pipeline
5. **Custom Subagents**: Add project-specific subagents for specialized analysis

## Troubleshooting

### "Permission Denied" Error
Ensure the script has execute permissions:
```bash
chmod +x repo_analyzer.py
```

### Git Commands Failing
Ensure you're in a git repository and git is installed:
```bash
git --version
```

### Large Repositories
For very large repositories, the analysis may take a few minutes. Consider:
- Running with `--summary-only` for faster results
- Analyzing specific subdirectories

## Performance

- **Small repos** (<100 files): < 1 second
- **Medium repos** (100-1000 files): 1-5 seconds
- **Large repos** (1000-10000 files): 5-30 seconds
- **Very large repos** (10000+ files): 30+ seconds

## Contributing

To contribute:
1. Add new subagents for specialized analysis
2. Improve detection patterns
3. Add support for more languages/frameworks
4. Enhance security scanning
5. Improve recommendation logic

## License

This tool is part of the Gyposiitory project.

## Changelog

### Version 1.0.0 (2025-12-03)
- Initial release
- 11 specialized subagents
- JSON schema validation
- Comprehensive analysis coverage
- Security scanning
- Recommendation engine

---

**Created for AI-assisted repository analysis and documentation**
