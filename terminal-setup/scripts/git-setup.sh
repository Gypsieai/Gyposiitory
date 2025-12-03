#!/usr/bin/env bash

###############################################################################
# Git Configuration Script
#
# This script sets up useful git configurations and aliases
###############################################################################

set -e

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

###############################################################################
# Git Configuration
###############################################################################

configure_git() {
    print_info "Configuring Git..."

    # Check if git is installed
    if ! command -v git &> /dev/null; then
        print_warning "Git is not installed. Skipping git configuration."
        return 1
    fi

    # Core settings
    print_info "Setting core configurations..."
    git config --global core.autocrlf input
    git config --global core.editor "${EDITOR:-vim}"
    git config --global init.defaultBranch main

    # Color settings
    print_info "Enabling colors..."
    git config --global color.ui auto
    git config --global color.branch.current "yellow reverse"
    git config --global color.branch.local yellow
    git config --global color.branch.remote green
    git config --global color.diff.meta "yellow bold"
    git config --global color.diff.frag "magenta bold"
    git config --global color.diff.old "red bold"
    git config --global color.diff.new "green bold"
    git config --global color.status.added yellow
    git config --global color.status.changed green
    git config --global color.status.untracked cyan

    # Performance settings
    print_info "Optimizing performance..."
    git config --global core.preloadindex true
    git config --global core.fscache true
    git config --global gc.auto 256

    # Useful settings
    print_info "Setting useful defaults..."
    git config --global pull.rebase false
    git config --global push.default simple
    git config --global fetch.prune true
    git config --global diff.colorMoved default

    # Better diff
    git config --global diff.algorithm histogram

    print_success "Git core configuration complete"
}

###############################################################################
# Git Aliases
###############################################################################

setup_git_aliases() {
    print_info "Setting up Git aliases..."

    # Status and info
    git config --global alias.st status
    git config --global alias.br branch
    git config --global alias.co checkout
    git config --global alias.cob 'checkout -b'

    # Committing
    git config --global alias.ci commit
    git config --global alias.cm 'commit -m'
    git config --global alias.ca 'commit --amend'
    git config --global alias.can 'commit --amend --no-edit'

    # Logging
    git config --global alias.lg "log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
    git config --global alias.lga "log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit --all"
    git config --global alias.ls "log --pretty=format:'%C(yellow)%h %C(blue)%ad %C(red)%d %C(reset)%s %C(green)[%cn]' --decorate --date=short"
    git config --global alias.ll "log --stat --abbrev-commit"

    # Diff
    git config --global alias.df diff
    git config --global alias.dfs 'diff --staged'
    git config --global alias.dfc 'diff --cached'

    # Stash
    git config --global alias.sl 'stash list'
    git config --global alias.sa 'stash apply'
    git config --global alias.ss 'stash save'
    git config --global alias.sp 'stash pop'

    # Branch management
    git config --global alias.branches 'branch -a'
    git config --global alias.tags 'tag -l'
    git config --global alias.remotes 'remote -v'

    # Useful shortcuts
    git config --global alias.unstage 'reset HEAD --'
    git config --global alias.last 'log -1 HEAD --stat'
    git config --global alias.uncommit 'reset --soft HEAD~1'
    git config --global alias.undo 'reset --hard HEAD~1'
    git config --global alias.amend 'commit --amend --no-edit'

    # Find and search
    git config --global alias.find 'log --all --oneline --name-status --grep'
    git config --global alias.who 'shortlog -s -n --all --no-merges'

    # Clean up
    git config --global alias.cleanup '!git branch --merged | grep -v "\*" | grep -v "main" | grep -v "master" | xargs -n 1 git branch -d'

    print_success "Git aliases configured"
}

###############################################################################
# Git Ignore Global
###############################################################################

setup_global_gitignore() {
    print_info "Setting up global .gitignore..."

    local gitignore_global="$HOME/.gitignore_global"

    cat > "$gitignore_global" << 'EOF'
# OS Files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
Desktop.ini

# Editor files
*~
*.swp
*.swo
*.swn
.idea/
.vscode/
*.sublime-project
*.sublime-workspace

# Temporary files
*.log
*.tmp
*.temp
*.bak
*.cache

# Environment files (sensitive)
.env.local
.env.*.local

# Node
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Python
__pycache__/
*.py[cod]
*$py.class
.Python
*.so
.pytest_cache/
.coverage

# Build outputs
dist/
build/
*.egg-info/
target/

# IDE
.idea/
.vscode/
*.iml
EOF

    git config --global core.excludesfile "$gitignore_global"
    print_success "Global .gitignore created at $gitignore_global"
}

###############################################################################
# Main Execution
###############################################################################

main() {
    echo ""
    echo "Git Configuration Setup"
    echo "======================"
    echo ""

    configure_git
    setup_git_aliases
    setup_global_gitignore

    echo ""
    print_success "Git configuration complete!"
    echo ""
    print_info "To see your git config: git config --global --list"
    echo ""
}

main "$@"
