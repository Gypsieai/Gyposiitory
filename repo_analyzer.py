#!/usr/bin/env python3
"""
Repository Analyzer with Subagent Architecture

This script analyzes a repository and structures the information
according to the defined schema using multiple analysis agents.
"""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any
from collections import defaultdict


class RepositoryAnalyzer:
    """Main analyzer that coordinates subagent analysis tasks"""

    def __init__(self, repo_path: str = "."):
        self.repo_path = Path(repo_path).resolve()
        self.analysis_result = {
            "metadata": {},
            "structure": {},
            "technology_stack": {},
            "dependencies": {},
            "code_patterns": {},
            "entry_points": [],
            "configuration": {},
            "testing": {},
            "documentation": {},
            "git_info": {},
            "security": {},
            "recommendations": []
        }

    def analyze(self) -> Dict[str, Any]:
        """Coordinate all analysis subagents"""
        print("🔍 Starting repository analysis...")

        # Metadata analysis
        self.analyze_metadata()

        # Structure analysis (Subagent 1)
        self.analyze_structure()

        # Technology stack analysis (Subagent 2)
        self.analyze_technology_stack()

        # Dependencies analysis (Subagent 3)
        self.analyze_dependencies()

        # Code patterns analysis (Subagent 4)
        self.analyze_code_patterns()

        # Entry points analysis (Subagent 5)
        self.analyze_entry_points()

        # Configuration analysis (Subagent 6)
        self.analyze_configuration()

        # Testing analysis (Subagent 7)
        self.analyze_testing()

        # Documentation analysis (Subagent 8)
        self.analyze_documentation()

        # Git info analysis (Subagent 9)
        self.analyze_git_info()

        # Security analysis (Subagent 10)
        self.analyze_security()

        # Generate recommendations (Subagent 11)
        self.generate_recommendations()

        print("✅ Analysis complete!")
        return self.analysis_result

    def analyze_metadata(self):
        """Analyze basic repository metadata"""
        print("📊 Analyzing metadata...")
        self.analysis_result["metadata"] = {
            "repository_name": self.repo_path.name,
            "analysis_date": datetime.now().isoformat(),
            "analyzer_version": "1.0.0",
            "repository_path": str(self.repo_path)
        }

    def analyze_structure(self):
        """Subagent 1: Analyze directory structure"""
        print("📁 Analyzing structure...")

        # Count files and directories
        all_files = []
        all_dirs = []
        file_types = defaultdict(lambda: {"count": 0, "paths": []})

        for root, dirs, files in os.walk(self.repo_path):
            # Skip .git directory
            if '.git' in root:
                continue

            rel_root = os.path.relpath(root, self.repo_path)
            if rel_root != '.':
                all_dirs.append(rel_root)

            for file in files:
                file_path = os.path.join(rel_root, file) if rel_root != '.' else file
                all_files.append(file_path)

                # Categorize by extension
                ext = Path(file).suffix or 'no_extension'
                file_types[ext]["count"] += 1
                file_types[ext]["paths"].append(file_path)

        # Analyze root directories
        root_dirs = []
        for item in os.listdir(self.repo_path):
            item_path = self.repo_path / item
            if item_path.is_dir() and item != '.git':
                subdir_count = sum(1 for _ in item_path.rglob('*') if _.is_dir())
                file_count = sum(1 for _ in item_path.rglob('*') if _.is_file())

                root_dirs.append({
                    "name": item,
                    "path": item,
                    "purpose": self._infer_directory_purpose(item),
                    "file_count": file_count,
                    "subdirectories": [d.name for d in item_path.iterdir() if d.is_dir()]
                })

        self.analysis_result["structure"] = {
            "root_directories": root_dirs,
            "file_types": dict(file_types),
            "total_files": len(all_files),
            "total_directories": len(all_dirs)
        }

    def analyze_technology_stack(self):
        """Subagent 2: Identify technology stack"""
        print("🔧 Analyzing technology stack...")

        languages = []
        frameworks = []
        build_tools = []
        package_managers = []
        testing_frameworks = []

        # Language detection based on file extensions
        lang_map = {
            '.py': 'Python',
            '.js': 'JavaScript',
            '.ts': 'TypeScript',
            '.java': 'Java',
            '.cpp': 'C++',
            '.c': 'C',
            '.go': 'Go',
            '.rs': 'Rust',
            '.rb': 'Ruby',
            '.php': 'PHP',
            '.swift': 'Swift',
            '.kt': 'Kotlin',
            '.scala': 'Scala',
            '.sh': 'Shell',
            '.md': 'Markdown',
            '.json': 'JSON',
            '.yaml': 'YAML',
            '.yml': 'YAML'
        }

        lang_stats = defaultdict(lambda: {"count": 0, "files": []})

        for root, _, files in os.walk(self.repo_path):
            if '.git' in root:
                continue
            for file in files:
                ext = Path(file).suffix
                if ext in lang_map:
                    lang = lang_map[ext]
                    rel_path = os.path.relpath(os.path.join(root, file), self.repo_path)
                    lang_stats[lang]["count"] += 1
                    lang_stats[lang]["files"].append(rel_path)

        total_code_files = sum(stats["count"] for stats in lang_stats.values())

        for lang, stats in lang_stats.items():
            if lang not in ['Markdown', 'JSON', 'YAML']:  # Exclude doc/config files
                percentage = (stats["count"] / total_code_files * 100) if total_code_files > 0 else 0
                languages.append({
                    "name": lang,
                    "percentage": round(percentage, 2),
                    "files": stats["files"][:5]  # Sample files
                })

        # Detect package managers and build tools
        if (self.repo_path / 'package.json').exists():
            package_managers.append('npm')
            build_tools.append('Node.js')
        if (self.repo_path / 'requirements.txt').exists() or (self.repo_path / 'setup.py').exists():
            package_managers.append('pip')
        if (self.repo_path / 'Gemfile').exists():
            package_managers.append('bundler')
        if (self.repo_path / 'go.mod').exists():
            package_managers.append('go modules')
        if (self.repo_path / 'Cargo.toml').exists():
            package_managers.append('cargo')
        if (self.repo_path / 'pom.xml').exists():
            build_tools.append('Maven')
        if (self.repo_path / 'build.gradle').exists():
            build_tools.append('Gradle')
        if (self.repo_path / 'Makefile').exists():
            build_tools.append('Make')

        self.analysis_result["technology_stack"] = {
            "languages": sorted(languages, key=lambda x: x["percentage"], reverse=True),
            "frameworks": frameworks,
            "build_tools": build_tools,
            "package_managers": package_managers,
            "testing_frameworks": testing_frameworks
        }

    def analyze_dependencies(self):
        """Subagent 3: Analyze project dependencies"""
        print("📦 Analyzing dependencies...")

        package_files = []
        main_deps = []
        dev_deps = []

        # Check for package.json
        package_json = self.repo_path / 'package.json'
        if package_json.exists():
            try:
                with open(package_json) as f:
                    data = json.load(f)
                    deps_count = len(data.get('dependencies', {})) + len(data.get('devDependencies', {}))
                    package_files.append({
                        "file": "package.json",
                        "type": "npm",
                        "dependencies_count": deps_count
                    })
                    main_deps.extend(data.get('dependencies', {}).keys())
                    dev_deps.extend(data.get('devDependencies', {}).keys())
            except:
                pass

        # Check for requirements.txt
        requirements = self.repo_path / 'requirements.txt'
        if requirements.exists():
            try:
                with open(requirements) as f:
                    deps = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                    package_files.append({
                        "file": "requirements.txt",
                        "type": "pip",
                        "dependencies_count": len(deps)
                    })
                    main_deps.extend(deps)
            except:
                pass

        self.analysis_result["dependencies"] = {
            "package_files": package_files,
            "main_dependencies": main_deps,
            "dev_dependencies": dev_deps
        }

    def analyze_code_patterns(self):
        """Subagent 4: Analyze code patterns and conventions"""
        print("🎨 Analyzing code patterns...")

        # Detect architecture style based on directory structure
        arch_style = "Unknown"
        design_patterns = []

        dirs = [d.name for d in self.repo_path.iterdir() if d.is_dir() and d.name != '.git']

        if 'src' in dirs:
            arch_style = "Standard source-based"
        if 'app' in dirs and 'models' in dirs:
            arch_style = "MVC-like"
        if 'components' in dirs:
            design_patterns.append("Component-based")
        if 'services' in dirs:
            design_patterns.append("Service-oriented")

        # Naming conventions (would need more sophisticated analysis)
        naming = {
            "files": "mixed",
            "functions": "detected from code analysis",
            "classes": "detected from code analysis",
            "variables": "detected from code analysis"
        }

        self.analysis_result["code_patterns"] = {
            "architecture_style": arch_style,
            "design_patterns": design_patterns,
            "naming_conventions": naming,
            "code_organization": "To be determined through deeper analysis"
        }

    def analyze_entry_points(self):
        """Subagent 5: Find entry points"""
        print("🚪 Analyzing entry points...")

        entry_points = []

        # Common entry point files
        entry_files = [
            ('index.js', 'JavaScript entry point'),
            ('index.ts', 'TypeScript entry point'),
            ('main.py', 'Python main entry point'),
            ('app.py', 'Python application entry point'),
            ('main.go', 'Go main entry point'),
            ('Main.java', 'Java main entry point'),
            ('index.html', 'HTML entry point')
        ]

        for filename, description in entry_files:
            if (self.repo_path / filename).exists():
                entry_points.append({
                    "file": filename,
                    "type": "main",
                    "description": description
                })

        self.analysis_result["entry_points"] = entry_points

    def analyze_configuration(self):
        """Subagent 6: Analyze configuration files"""
        print("⚙️  Analyzing configuration...")

        config_files = []
        config_patterns = [
            '*.config.js', '*.config.ts', '.env*', 'config.*',
            '*.yml', '*.yaml', '*.toml', '*.ini', 'Dockerfile'
        ]

        for pattern in config_patterns:
            config_files.extend([
                str(f.relative_to(self.repo_path))
                for f in self.repo_path.rglob(pattern)
                if '.git' not in str(f)
            ])

        self.analysis_result["configuration"] = {
            "config_files": config_files,
            "environment_variables": [],  # Would need to parse .env files
            "build_config": [f for f in config_files if 'build' in f.lower()]
        }

    def analyze_testing(self):
        """Subagent 7: Analyze testing setup"""
        print("🧪 Analyzing testing setup...")

        test_dirs = []
        test_files = []
        testing_frameworks = []

        # Find test directories
        for item in self.repo_path.rglob('*'):
            if item.is_dir() and any(test_name in item.name.lower() for test_name in ['test', 'tests', 'spec', '__tests__']):
                if '.git' not in str(item):
                    test_dirs.append(str(item.relative_to(self.repo_path)))

        # Find test files
        test_patterns = ['*test*.py', '*test*.js', '*test*.ts', '*spec*.js', '*spec*.ts']
        for pattern in test_patterns:
            test_files.extend([
                str(f.relative_to(self.repo_path))
                for f in self.repo_path.rglob(pattern)
                if '.git' not in str(f)
            ])

        # Detect testing frameworks
        if (self.repo_path / 'pytest.ini').exists() or any('pytest' in f for f in test_files):
            testing_frameworks.append('pytest')
        if (self.repo_path / 'jest.config.js').exists():
            testing_frameworks.append('jest')

        self.analysis_result["testing"] = {
            "test_directories": test_dirs,
            "test_files_count": len(test_files),
            "testing_frameworks": testing_frameworks,
            "coverage_config": ""
        }

    def analyze_documentation(self):
        """Subagent 8: Analyze documentation"""
        print("📚 Analyzing documentation...")

        readme_exists = False
        readme_path = ""
        doc_dirs = []

        # Check for README
        for readme_name in ['README.md', 'README.rst', 'README.txt', 'README']:
            if (self.repo_path / readme_name).exists():
                readme_exists = True
                readme_path = readme_name
                break

        # Find documentation directories
        for item in self.repo_path.rglob('*'):
            if item.is_dir() and any(doc_name in item.name.lower() for doc_name in ['doc', 'docs', 'documentation']):
                if '.git' not in str(item):
                    doc_dirs.append(str(item.relative_to(self.repo_path)))

        self.analysis_result["documentation"] = {
            "readme_exists": readme_exists,
            "readme_path": readme_path,
            "documentation_directories": doc_dirs,
            "inline_documentation_style": "To be determined",
            "api_documentation": False
        }

    def analyze_git_info(self):
        """Subagent 9: Analyze git repository info"""
        print("📜 Analyzing git info...")

        try:
            # Get branch count
            branch_count = len(subprocess.check_output(
                ['git', 'branch', '-a'], cwd=self.repo_path
            ).decode().strip().split('\n'))

            # Get current branch
            current_branch = subprocess.check_output(
                ['git', 'branch', '--show-current'], cwd=self.repo_path
            ).decode().strip()

            # Get recent commits
            recent_commits = subprocess.check_output(
                ['git', 'log', '--oneline', '-5'], cwd=self.repo_path
            ).decode().strip().split('\n')

            gitignore_exists = (self.repo_path / '.gitignore').exists()

            self.analysis_result["git_info"] = {
                "branch_count": branch_count,
                "current_branch": current_branch,
                "recent_commits": recent_commits,
                "contributors": 0,  # Would need git log analysis
                "gitignore_exists": gitignore_exists
            }
        except:
            self.analysis_result["git_info"] = {
                "branch_count": 0,
                "current_branch": "",
                "recent_commits": [],
                "contributors": 0,
                "gitignore_exists": False
            }

    def analyze_security(self):
        """Subagent 10: Analyze security aspects"""
        print("🔒 Analyzing security...")

        security_files = []
        potential_vulnerabilities = []
        secrets_detected = False

        # Check for security-related files
        security_file_names = [
            'SECURITY.md', '.snyk', 'security.txt',
            'SECURITY.txt', '.dependabot/config.yml'
        ]

        for sec_file in security_file_names:
            if (self.repo_path / sec_file).exists():
                security_files.append(sec_file)

        # Check for potential secrets (basic check)
        env_files = list(self.repo_path.glob('.env*'))
        if env_files:
            potential_vulnerabilities.append(
                "Environment files detected - ensure they're in .gitignore"
            )

        self.analysis_result["security"] = {
            "security_files": security_files,
            "potential_vulnerabilities": potential_vulnerabilities,
            "secrets_detected": secrets_detected
        }

    def generate_recommendations(self):
        """Subagent 11: Generate recommendations"""
        print("💡 Generating recommendations...")

        recommendations = []

        # Check if README exists
        if not self.analysis_result["documentation"]["readme_exists"]:
            recommendations.append({
                "category": "documentation",
                "priority": "high",
                "recommendation": "Add a README.md file",
                "rationale": "README provides essential information for users and contributors"
            })

        # Check if tests exist
        if self.analysis_result["testing"]["test_files_count"] == 0:
            recommendations.append({
                "category": "testing",
                "priority": "high",
                "recommendation": "Add test coverage",
                "rationale": "Tests ensure code quality and prevent regressions"
            })

        # Check if .gitignore exists
        if not self.analysis_result["git_info"].get("gitignore_exists", False):
            recommendations.append({
                "category": "git",
                "priority": "medium",
                "recommendation": "Add .gitignore file",
                "rationale": "Prevents committing unnecessary or sensitive files"
            })

        # Check dependency management
        if not self.analysis_result["dependencies"]["package_files"]:
            recommendations.append({
                "category": "dependencies",
                "priority": "medium",
                "recommendation": "Add dependency management file",
                "rationale": "Makes the project easier to set up and maintain"
            })

        self.analysis_result["recommendations"] = recommendations

    def _infer_directory_purpose(self, dir_name: str) -> str:
        """Infer the purpose of a directory from its name"""
        purpose_map = {
            'src': 'Source code',
            'lib': 'Library code',
            'test': 'Test files',
            'tests': 'Test files',
            'docs': 'Documentation',
            'doc': 'Documentation',
            'examples': 'Example code',
            'scripts': 'Utility scripts',
            'tools': 'Development tools',
            'config': 'Configuration files',
            'assets': 'Static assets',
            'public': 'Public assets',
            'static': 'Static files',
            'build': 'Build output',
            'dist': 'Distribution files',
            'node_modules': 'Node.js dependencies',
            'vendor': 'Third-party dependencies',
            '.github': 'GitHub configuration',
            '.vscode': 'VS Code configuration'
        }
        return purpose_map.get(dir_name.lower(), 'Unknown purpose')

    def save_results(self, output_file: str = "repository_analysis.json"):
        """Save analysis results to JSON file"""
        output_path = self.repo_path / output_file
        with open(output_path, 'w') as f:
            json.dump(self.analysis_result, f, indent=2)
        print(f"💾 Analysis saved to {output_path}")
        return output_path


def main():
    """Main execution function"""
    import sys

    repo_path = sys.argv[1] if len(sys.argv) > 1 else "."

    print(f"🚀 Repository Analyzer v1.0.0")
    print(f"📂 Analyzing: {repo_path}\n")

    analyzer = RepositoryAnalyzer(repo_path)
    results = analyzer.analyze()
    output_file = analyzer.save_results()

    print(f"\n✨ Analysis complete! Results saved to {output_file}")
    print(f"\n📊 Summary:")
    print(f"  - Total files: {results['structure']['total_files']}")
    print(f"  - Total directories: {results['structure']['total_directories']}")
    print(f"  - Languages detected: {len(results['technology_stack']['languages'])}")
    print(f"  - Recommendations: {len(results['recommendations'])}")


if __name__ == "__main__":
    main()
