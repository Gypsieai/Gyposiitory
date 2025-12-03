#!/usr/bin/env python3
"""
Repository Analyzer with Subagent Architecture

This script analyzes a repository and organizes findings into a structured format
using a subagent-based approach where different agents handle specific analysis tasks.
"""

import os
import json
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional
from collections import defaultdict
import re


class SubAgentOrchestrator:
    """Orchestrates multiple specialized subagents for repository analysis"""

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path).resolve()
        self.analysis_results = {
            "metadata": {
                "repository_name": self.repo_path.name,
                "analysis_date": datetime.now().isoformat(),
                "analyzer_version": "1.0.0",
                "repository_path": str(self.repo_path)
            }
        }

    def orchestrate_analysis(self) -> Dict[str, Any]:
        """Main orchestration method that delegates to specialized subagents"""
        print("🤖 Starting Repository Analysis with Subagent Orchestration")
        print("=" * 60)

        # Execute subagents in sequence
        subagents = [
            ("Structure Analysis", self._structure_agent),
            ("Technology Detection", self._technology_agent),
            ("Dependency Analysis", self._dependency_agent),
            ("Code Pattern Detection", self._pattern_agent),
            ("Entry Point Discovery", self._entry_point_agent),
            ("Configuration Analysis", self._config_agent),
            ("Testing Infrastructure", self._testing_agent),
            ("Documentation Analysis", self._documentation_agent),
            ("Git Information", self._git_agent),
            ("Security Scan", self._security_agent),
            ("Recommendations", self._recommendation_agent)
        ]

        for agent_name, agent_method in subagents:
            print(f"\n📍 Subagent: {agent_name}")
            try:
                agent_method()
                print(f"   ✓ Completed")
            except Exception as e:
                print(f"   ✗ Error: {e}")

        print("\n" + "=" * 60)
        print("✅ Analysis Complete")

        return self.analysis_results

    def _structure_agent(self):
        """Subagent: Analyzes repository structure"""
        structure = {
            "root_directories": [],
            "file_types": defaultdict(lambda: {"count": 0, "paths": []}),
            "total_files": 0,
            "total_directories": 0
        }

        # Scan directories
        for item in self.repo_path.iterdir():
            if item.name.startswith('.'):
                continue

            if item.is_dir():
                structure["total_directories"] += 1
                files = list(item.rglob('*'))
                file_count = sum(1 for f in files if f.is_file())
                subdirs = [str(d.relative_to(self.repo_path))
                          for d in files if d.is_dir()]

                structure["root_directories"].append({
                    "name": item.name,
                    "path": str(item.relative_to(self.repo_path)),
                    "purpose": self._infer_directory_purpose(item.name),
                    "file_count": file_count,
                    "subdirectories": subdirs[:10]  # Limit to first 10
                })

        # Scan files and categorize by extension
        for file_path in self.repo_path.rglob('*'):
            if file_path.is_file() and not any(part.startswith('.') for part in file_path.parts):
                structure["total_files"] += 1
                ext = file_path.suffix or "no_extension"
                structure["file_types"][ext]["count"] += 1
                structure["file_types"][ext]["paths"].append(
                    str(file_path.relative_to(self.repo_path))
                )

        # Convert defaultdict to regular dict for JSON serialization
        structure["file_types"] = dict(structure["file_types"])
        self.analysis_results["structure"] = structure

    def _technology_agent(self):
        """Subagent: Detects technologies, languages, and frameworks"""
        tech_stack = {
            "languages": [],
            "frameworks": [],
            "build_tools": [],
            "package_managers": [],
            "testing_frameworks": []
        }

        # Language detection based on file extensions
        language_map = {
            '.py': 'Python',
            '.js': 'JavaScript',
            '.ts': 'TypeScript',
            '.java': 'Java',
            '.go': 'Go',
            '.rs': 'Rust',
            '.cpp': 'C++',
            '.c': 'C',
            '.rb': 'Ruby',
            '.php': 'PHP',
            '.swift': 'Swift',
            '.kt': 'Kotlin',
            '.scala': 'Scala',
            '.sh': 'Shell',
            '.yml': 'YAML',
            '.yaml': 'YAML',
            '.json': 'JSON',
            '.md': 'Markdown',
            '.html': 'HTML',
            '.css': 'CSS',
            '.sql': 'SQL'
        }

        file_types = self.analysis_results.get("structure", {}).get("file_types", {})
        total_code_files = sum(v["count"] for k, v in file_types.items()
                               if k in language_map)

        for ext, info in file_types.items():
            if ext in language_map:
                lang = language_map[ext]
                percentage = (info["count"] / total_code_files * 100) if total_code_files > 0 else 0
                tech_stack["languages"].append({
                    "name": lang,
                    "percentage": round(percentage, 2),
                    "files": info["paths"][:5]  # Sample files
                })

        # Sort by percentage
        tech_stack["languages"].sort(key=lambda x: x["percentage"], reverse=True)

        # Detect frameworks and tools from common files
        detection_patterns = {
            "package.json": {"package_managers": ["npm"], "possible_frameworks": ["Node.js"]},
            "package-lock.json": {"package_managers": ["npm"]},
            "yarn.lock": {"package_managers": ["yarn"]},
            "pnpm-lock.yaml": {"package_managers": ["pnpm"]},
            "requirements.txt": {"package_managers": ["pip"]},
            "Pipfile": {"package_managers": ["pipenv"]},
            "pyproject.toml": {"package_managers": ["poetry/pip"]},
            "Cargo.toml": {"package_managers": ["cargo"], "possible_frameworks": ["Rust"]},
            "go.mod": {"package_managers": ["go modules"], "possible_frameworks": ["Go"]},
            "pom.xml": {"build_tools": ["Maven"], "possible_frameworks": ["Java"]},
            "build.gradle": {"build_tools": ["Gradle"], "possible_frameworks": ["Java"]},
            "Makefile": {"build_tools": ["Make"]},
            "CMakeLists.txt": {"build_tools": ["CMake"]},
            "webpack.config.js": {"build_tools": ["Webpack"]},
            "vite.config.js": {"build_tools": ["Vite"]},
            "tsconfig.json": {"possible_frameworks": ["TypeScript"]},
            "jest.config.js": {"testing_frameworks": ["Jest"]},
            "pytest.ini": {"testing_frameworks": ["pytest"]},
            ".eslintrc": {"build_tools": ["ESLint"]},
            "docker-compose.yml": {"build_tools": ["Docker Compose"]},
            "Dockerfile": {"build_tools": ["Docker"]}
        }

        for file_name, indicators in detection_patterns.items():
            if (self.repo_path / file_name).exists():
                for category, values in indicators.items():
                    if category == "possible_frameworks":
                        tech_stack["frameworks"].extend(values)
                    elif category in tech_stack:
                        tech_stack[category].extend(values)

        # Remove duplicates
        for key in ["frameworks", "build_tools", "package_managers", "testing_frameworks"]:
            tech_stack[key] = list(set(tech_stack[key]))

        self.analysis_results["technology_stack"] = tech_stack

    def _dependency_agent(self):
        """Subagent: Analyzes project dependencies"""
        dependencies = {
            "package_files": [],
            "main_dependencies": [],
            "dev_dependencies": []
        }

        # Check package.json
        package_json = self.repo_path / "package.json"
        if package_json.exists():
            try:
                with open(package_json) as f:
                    data = json.load(f)
                    deps = data.get("dependencies", {})
                    dev_deps = data.get("devDependencies", {})

                    dependencies["package_files"].append({
                        "file": "package.json",
                        "type": "npm",
                        "dependencies_count": len(deps) + len(dev_deps)
                    })
                    dependencies["main_dependencies"].extend(list(deps.keys())[:20])
                    dependencies["dev_dependencies"].extend(list(dev_deps.keys())[:20])
            except Exception as e:
                print(f"   Warning: Could not parse package.json: {e}")

        # Check requirements.txt
        requirements = self.repo_path / "requirements.txt"
        if requirements.exists():
            try:
                with open(requirements) as f:
                    deps = [line.split('==')[0].split('>=')[0].split('<=')[0].strip()
                           for line in f if line.strip() and not line.startswith('#')]
                    dependencies["package_files"].append({
                        "file": "requirements.txt",
                        "type": "pip",
                        "dependencies_count": len(deps)
                    })
                    dependencies["main_dependencies"].extend(deps[:20])
            except Exception as e:
                print(f"   Warning: Could not parse requirements.txt: {e}")

        # Check Cargo.toml
        cargo_toml = self.repo_path / "Cargo.toml"
        if cargo_toml.exists():
            try:
                with open(cargo_toml) as f:
                    content = f.read()
                    # Simple parsing (not full TOML parser)
                    deps = re.findall(r'^(\w+)\s*=', content, re.MULTILINE)
                    dependencies["package_files"].append({
                        "file": "Cargo.toml",
                        "type": "cargo",
                        "dependencies_count": len(deps)
                    })
                    dependencies["main_dependencies"].extend(deps[:20])
            except Exception as e:
                print(f"   Warning: Could not parse Cargo.toml: {e}")

        self.analysis_results["dependencies"] = dependencies

    def _pattern_agent(self):
        """Subagent: Detects code patterns and conventions"""
        patterns = {
            "architecture_style": "Unknown",
            "design_patterns": [],
            "naming_conventions": {
                "files": "Unknown",
                "functions": "Unknown",
                "classes": "Unknown",
                "variables": "Unknown"
            },
            "code_organization": "Unknown"
        }

        # Detect architecture from directory structure
        dirs = [d.name.lower() for d in self.repo_path.iterdir() if d.is_dir() and not d.name.startswith('.')]

        if 'src' in dirs or 'lib' in dirs:
            patterns["code_organization"] = "Source-based organization"
        if 'components' in dirs or any('component' in d for d in dirs):
            patterns["architecture_style"] = "Component-based"
            patterns["design_patterns"].append("Component Pattern")
        if 'controllers' in dirs and 'models' in dirs and 'views' in dirs:
            patterns["architecture_style"] = "MVC (Model-View-Controller)"
            patterns["design_patterns"].append("MVC")
        if 'services' in dirs:
            patterns["design_patterns"].append("Service Layer")
        if 'middleware' in dirs:
            patterns["design_patterns"].append("Middleware Pattern")

        # Detect naming conventions from file names
        file_names = [f.name for f in self.repo_path.rglob('*')
                     if f.is_file() and not any(part.startswith('.') for part in f.parts)]

        if file_names:
            # Check file naming
            snake_case = sum(1 for f in file_names if '_' in f and f.islower())
            kebab_case = sum(1 for f in file_names if '-' in f and f.islower())
            camel_case = sum(1 for f in file_names if f[0].isupper() and not '_' in f and not '-' in f)

            if snake_case > kebab_case and snake_case > camel_case:
                patterns["naming_conventions"]["files"] = "snake_case"
            elif kebab_case > snake_case:
                patterns["naming_conventions"]["files"] = "kebab-case"
            elif camel_case > snake_case:
                patterns["naming_conventions"]["files"] = "PascalCase"

        self.analysis_results["code_patterns"] = patterns

    def _entry_point_agent(self):
        """Subagent: Discovers application entry points"""
        entry_points = []

        common_entry_points = {
            "main.py": "Python main entry point",
            "__main__.py": "Python package entry point",
            "app.py": "Python application entry point",
            "index.js": "JavaScript entry point",
            "main.js": "JavaScript main entry point",
            "server.js": "Node.js server entry point",
            "index.ts": "TypeScript entry point",
            "main.ts": "TypeScript main entry point",
            "main.go": "Go main entry point",
            "main.rs": "Rust main entry point (in src/)",
            "index.html": "HTML entry point",
            "App.java": "Java application class",
            "Main.java": "Java main class"
        }

        for file_name, description in common_entry_points.items():
            matches = list(self.repo_path.rglob(file_name))
            for match in matches:
                if not any(part.startswith('.') for part in match.parts):
                    entry_points.append({
                        "file": str(match.relative_to(self.repo_path)),
                        "type": file_name.split('.')[-1],
                        "description": description
                    })

        # Check package.json for entry points
        package_json = self.repo_path / "package.json"
        if package_json.exists():
            try:
                with open(package_json) as f:
                    data = json.load(f)
                    if "main" in data:
                        entry_points.append({
                            "file": data["main"],
                            "type": "npm-main",
                            "description": "npm package main entry point"
                        })
                    if "scripts" in data and "start" in data["scripts"]:
                        entry_points.append({
                            "file": "package.json (start script)",
                            "type": "npm-script",
                            "description": f"npm start: {data['scripts']['start']}"
                        })
            except Exception:
                pass

        self.analysis_results["entry_points"] = entry_points

    def _config_agent(self):
        """Subagent: Analyzes configuration files"""
        config = {
            "config_files": [],
            "environment_variables": [],
            "build_config": []
        }

        config_patterns = [
            "*.config.js", "*.config.ts", ".env*", "*.yml", "*.yaml",
            "*.toml", "*.ini", "*.conf", "config/*"
        ]

        for pattern in config_patterns:
            matches = self.repo_path.rglob(pattern)
            for match in matches:
                if match.is_file() and not any(part.startswith('.git') for part in match.parts):
                    rel_path = str(match.relative_to(self.repo_path))
                    config["config_files"].append(rel_path)

                    if 'build' in match.name or 'webpack' in match.name or 'vite' in match.name:
                        config["build_config"].append(rel_path)

        # Look for .env files and extract variable names (not values)
        for env_file in self.repo_path.glob('.env*'):
            if env_file.is_file():
                try:
                    with open(env_file) as f:
                        for line in f:
                            if '=' in line and not line.strip().startswith('#'):
                                var_name = line.split('=')[0].strip()
                                if var_name and var_name not in config["environment_variables"]:
                                    config["environment_variables"].append(var_name)
                except Exception:
                    pass

        self.analysis_results["configuration"] = config

    def _testing_agent(self):
        """Subagent: Analyzes testing infrastructure"""
        testing = {
            "test_directories": [],
            "test_files_count": 0,
            "testing_frameworks": [],
            "coverage_config": None
        }

        # Find test directories
        test_dir_patterns = ['test', 'tests', '__tests__', 'spec', 'specs']
        for pattern in test_dir_patterns:
            matches = list(self.repo_path.rglob(pattern))
            for match in matches:
                if match.is_dir() and not any(part.startswith('.') for part in match.parts):
                    rel_path = str(match.relative_to(self.repo_path))
                    testing["test_directories"].append(rel_path)

        # Count test files
        test_file_patterns = ['*test*.py', '*test*.js', '*test*.ts', '*spec*.js', '*spec*.ts']
        for pattern in test_file_patterns:
            testing["test_files_count"] += len(list(self.repo_path.rglob(pattern)))

        # Detect testing frameworks
        framework_indicators = {
            "jest.config.js": "Jest",
            "jest.config.ts": "Jest",
            "pytest.ini": "pytest",
            "vitest.config.js": "Vitest",
            "karma.conf.js": "Karma",
            ".mocharc.json": "Mocha",
            "jasmine.json": "Jasmine"
        }

        for file_name, framework in framework_indicators.items():
            if (self.repo_path / file_name).exists():
                testing["testing_frameworks"].append(framework)

        # Check for coverage config
        coverage_files = [".coveragerc", "coverage.json", ".nycrc"]
        for file_name in coverage_files:
            if (self.repo_path / file_name).exists():
                testing["coverage_config"] = file_name
                break

        self.analysis_results["testing"] = testing

    def _documentation_agent(self):
        """Subagent: Analyzes documentation"""
        docs = {
            "readme_exists": False,
            "readme_path": None,
            "documentation_directories": [],
            "inline_documentation_style": "Unknown",
            "api_documentation": False
        }

        # Check for README
        readme_patterns = ["README.md", "README.rst", "README.txt", "README"]
        for pattern in readme_patterns:
            readme = self.repo_path / pattern
            if readme.exists():
                docs["readme_exists"] = True
                docs["readme_path"] = pattern
                break

        # Find documentation directories
        doc_patterns = ["docs", "doc", "documentation", "wiki"]
        for pattern in doc_patterns:
            doc_dir = self.repo_path / pattern
            if doc_dir.exists() and doc_dir.is_dir():
                docs["documentation_directories"].append(pattern)

        # Check for API documentation
        api_doc_indicators = ["openapi.yml", "openapi.yaml", "swagger.json", "api.md"]
        for indicator in api_doc_indicators:
            if (self.repo_path / indicator).exists():
                docs["api_documentation"] = True
                break

        # Also check in docs directories
        for docs_dir in docs["documentation_directories"]:
            for indicator in api_doc_indicators:
                if (self.repo_path / docs_dir / indicator).exists():
                    docs["api_documentation"] = True
                    break

        self.analysis_results["documentation"] = docs

    def _git_agent(self):
        """Subagent: Gathers git repository information"""
        git_info = {
            "branch_count": 0,
            "current_branch": None,
            "recent_commits": [],
            "contributors": 0,
            "gitignore_exists": False
        }

        if not (self.repo_path / ".git").exists():
            self.analysis_results["git_info"] = git_info
            return

        try:
            # Current branch
            result = subprocess.run(
                ["git", "branch", "--show-current"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                git_info["current_branch"] = result.stdout.strip()

            # Branch count
            result = subprocess.run(
                ["git", "branch", "-a"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                git_info["branch_count"] = len(result.stdout.strip().split('\n'))

            # Recent commits
            result = subprocess.run(
                ["git", "log", "--oneline", "-n", "5"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                git_info["recent_commits"] = result.stdout.strip().split('\n')

            # Contributors count
            result = subprocess.run(
                ["git", "shortlog", "-sn", "HEAD"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                git_info["contributors"] = len(result.stdout.strip().split('\n'))

        except Exception as e:
            print(f"   Warning: Git command failed: {e}")

        # Check for .gitignore
        git_info["gitignore_exists"] = (self.repo_path / ".gitignore").exists()

        self.analysis_results["git_info"] = git_info

    def _security_agent(self):
        """Subagent: Performs basic security analysis"""
        security = {
            "security_files": [],
            "potential_vulnerabilities": [],
            "secrets_detected": False
        }

        # Check for security-related files
        security_files = [
            "SECURITY.md",
            ".snyk",
            "security.txt",
            ".dependabot/config.yml",
            ".github/dependabot.yml"
        ]

        for file_name in security_files:
            if (self.repo_path / file_name).exists():
                security["security_files"].append(file_name)

        # Basic secret pattern detection (very simple)
        secret_patterns = [
            r'password\s*=\s*["\'].*["\']',
            r'api[_-]?key\s*=\s*["\'].*["\']',
            r'secret\s*=\s*["\'].*["\']',
            r'token\s*=\s*["\'].*["\']'
        ]

        # Scan a sample of code files
        code_extensions = ['.py', '.js', '.ts', '.java', '.go', '.rb', '.php']
        sample_files = []
        for ext in code_extensions:
            sample_files.extend(list(self.repo_path.rglob(f'*{ext}'))[:5])

        for file_path in sample_files:
            try:
                with open(file_path, 'r', errors='ignore') as f:
                    content = f.read()
                    for pattern in secret_patterns:
                        if re.search(pattern, content, re.IGNORECASE):
                            security["secrets_detected"] = True
                            security["potential_vulnerabilities"].append(
                                f"Potential hardcoded secret in {file_path.relative_to(self.repo_path)}"
                            )
                            break
            except Exception:
                pass

        self.analysis_results["security"] = security

    def _recommendation_agent(self):
        """Subagent: Generates recommendations based on analysis"""
        recommendations = []

        # Check for missing README
        if not self.analysis_results.get("documentation", {}).get("readme_exists"):
            recommendations.append({
                "category": "Documentation",
                "priority": "high",
                "recommendation": "Add a README.md file",
                "rationale": "README provides essential information for users and contributors"
            })

        # Check for missing tests
        if self.analysis_results.get("testing", {}).get("test_files_count", 0) == 0:
            recommendations.append({
                "category": "Testing",
                "priority": "high",
                "recommendation": "Add test coverage",
                "rationale": "Tests ensure code quality and prevent regressions"
            })

        # Check for missing .gitignore
        if not self.analysis_results.get("git_info", {}).get("gitignore_exists"):
            recommendations.append({
                "category": "Version Control",
                "priority": "medium",
                "recommendation": "Add .gitignore file",
                "rationale": "Prevents committing unnecessary or sensitive files"
            })

        # Check for potential security issues
        if self.analysis_results.get("security", {}).get("secrets_detected"):
            recommendations.append({
                "category": "Security",
                "priority": "high",
                "recommendation": "Review and remove hardcoded secrets",
                "rationale": "Hardcoded secrets pose a security risk"
            })

        # Check for missing CI/CD
        ci_files = [".github/workflows", ".gitlab-ci.yml", ".travis.yml", "Jenkinsfile"]
        has_ci = any((self.repo_path / f).exists() for f in ci_files)
        if not has_ci:
            recommendations.append({
                "category": "DevOps",
                "priority": "medium",
                "recommendation": "Set up CI/CD pipeline",
                "rationale": "Automated testing and deployment improve code quality"
            })

        # Check for missing documentation directory
        if len(self.analysis_results.get("documentation", {}).get("documentation_directories", [])) == 0:
            recommendations.append({
                "category": "Documentation",
                "priority": "low",
                "recommendation": "Create a docs/ directory",
                "rationale": "Centralized documentation helps maintainability"
            })

        self.analysis_results["recommendations"] = recommendations

    def _infer_directory_purpose(self, dir_name: str) -> str:
        """Infer the purpose of a directory from its name"""
        purposes = {
            "src": "Source code",
            "lib": "Library code",
            "app": "Application code",
            "components": "React/UI components",
            "pages": "Page components",
            "views": "View templates",
            "models": "Data models",
            "controllers": "Request controllers",
            "services": "Business logic services",
            "utils": "Utility functions",
            "helpers": "Helper functions",
            "middleware": "Middleware functions",
            "routes": "Route definitions",
            "api": "API endpoints",
            "config": "Configuration files",
            "public": "Public static assets",
            "static": "Static files",
            "assets": "Asset files",
            "styles": "Stylesheets",
            "css": "CSS files",
            "scss": "SCSS files",
            "images": "Image assets",
            "fonts": "Font files",
            "tests": "Test files",
            "test": "Test files",
            "__tests__": "Test files",
            "spec": "Specification tests",
            "docs": "Documentation",
            "doc": "Documentation",
            "scripts": "Build/utility scripts",
            "tools": "Development tools",
            "bin": "Binary/executable files",
            "dist": "Distribution/build output",
            "build": "Build output",
            "node_modules": "Node.js dependencies",
            "vendor": "Third-party dependencies",
            "migrations": "Database migrations",
            "seeds": "Database seeds",
            "fixtures": "Test fixtures"
        }
        return purposes.get(dir_name.lower(), "Unknown purpose")

    def save_results(self, output_path: Optional[str] = None):
        """Save analysis results to JSON file"""
        if output_path is None:
            output_path = self.repo_path / "repo_analysis_output.json"
        else:
            output_path = Path(output_path)

        with open(output_path, 'w') as f:
            json.dump(self.analysis_results, f, indent=2)

        print(f"\n💾 Results saved to: {output_path}")
        return output_path

    def generate_summary(self) -> str:
        """Generate a human-readable summary"""
        summary = []
        summary.append("=" * 60)
        summary.append("REPOSITORY ANALYSIS SUMMARY")
        summary.append("=" * 60)

        # Metadata
        meta = self.analysis_results["metadata"]
        summary.append(f"\n📦 Repository: {meta['repository_name']}")
        summary.append(f"📅 Analyzed: {meta['analysis_date']}")
        summary.append(f"📍 Path: {meta['repository_path']}")

        # Structure
        if "structure" in self.analysis_results:
            struct = self.analysis_results["structure"]
            summary.append(f"\n📁 Structure:")
            summary.append(f"   Files: {struct['total_files']}")
            summary.append(f"   Directories: {struct['total_directories']}")
            summary.append(f"   Root Directories: {len(struct['root_directories'])}")

        # Technology Stack
        if "technology_stack" in self.analysis_results:
            tech = self.analysis_results["technology_stack"]
            summary.append(f"\n💻 Technology Stack:")
            if tech["languages"]:
                summary.append(f"   Languages: {', '.join([l['name'] for l in tech['languages'][:3]])}")
            if tech["frameworks"]:
                summary.append(f"   Frameworks: {', '.join(tech['frameworks'][:5])}")
            if tech["build_tools"]:
                summary.append(f"   Build Tools: {', '.join(tech['build_tools'][:5])}")

        # Testing
        if "testing" in self.analysis_results:
            test = self.analysis_results["testing"]
            summary.append(f"\n🧪 Testing:")
            summary.append(f"   Test Files: {test['test_files_count']}")
            if test["testing_frameworks"]:
                summary.append(f"   Frameworks: {', '.join(test['testing_frameworks'])}")

        # Recommendations
        if "recommendations" in self.analysis_results:
            recs = self.analysis_results["recommendations"]
            if recs:
                summary.append(f"\n💡 Recommendations ({len(recs)}):")
                for rec in recs[:5]:
                    summary.append(f"   [{rec['priority'].upper()}] {rec['recommendation']}")

        summary.append("\n" + "=" * 60)

        return '\n'.join(summary)


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Analyze repository structure using subagent architecture"
    )
    parser.add_argument(
        "repo_path",
        nargs="?",
        default=".",
        help="Path to repository (default: current directory)"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output JSON file path",
        default=None
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="Only print summary, don't save JSON"
    )

    args = parser.parse_args()

    # Create orchestrator and run analysis
    orchestrator = SubAgentOrchestrator(args.repo_path)
    results = orchestrator.orchestrate_analysis()

    # Print summary
    print("\n" + orchestrator.generate_summary())

    # Save results unless summary-only
    if not args.summary_only:
        orchestrator.save_results(args.output)


if __name__ == "__main__":
    main()
