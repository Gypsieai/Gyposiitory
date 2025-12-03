#!/usr/bin/env bash

###############################################################################
# Gyposiitory Terminal Environment - Aliases
#
# This file defines useful aliases for development tasks.
# It is sourced by both bashrc and zshrc configurations.
###############################################################################

###############################################################################
# Navigation Aliases
###############################################################################

alias ..='cd ..'
alias ...='cd ../..'
alias ....='cd ../../..'
alias .....='cd ../../../..'

# Quick navigation to project root
alias cdp='cd $GYPOSIITORY_ROOT'
alias cdr='cd $GYPOSIITORY_ROOT'

###############################################################################
# List Files Aliases
###############################################################################

# Enhanced ls commands
if command -v eza &> /dev/null; then
    # Use eza if available (modern ls replacement)
    alias ls='eza'
    alias ll='eza -lh --git'
    alias la='eza -lah --git'
    alias lt='eza -lh --tree --level=2'
    alias lta='eza -lah --tree --level=2'
else
    # Fall back to standard ls with colors
    alias ls='ls --color=auto'
    alias ll='ls -lh --color=auto'
    alias la='ls -lah --color=auto'
fi

# Directory listing
alias lsd='ls -d */'

###############################################################################
# File Operations
###############################################################################

# Safety nets
alias rm='rm -i'
alias cp='cp -i'
alias mv='mv -i'

# Create parent directories as needed
alias mkdir='mkdir -p'

###############################################################################
# Search & Find
###############################################################################

# Grep with color
alias grep='grep --color=auto'
alias egrep='egrep --color=auto'
alias fgrep='fgrep --color=auto'

# Use ripgrep if available
if command -v rg &> /dev/null; then
    alias search='rg'
else
    alias search='grep -r'
fi

# Find files
alias f='find . -name'

###############################################################################
# Git Aliases
###############################################################################

alias g='git'
alias gs='git status'
alias ga='git add'
alias gaa='git add --all'
alias gc='git commit'
alias gcm='git commit -m'
alias gca='git commit --amend'
alias gp='git push'
alias gpl='git pull'
alias gf='git fetch'
alias gd='git diff'
alias gds='git diff --staged'
alias gl='git log --oneline --graph --decorate'
alias gla='git log --oneline --graph --decorate --all'
alias gb='git branch'
alias gba='git branch -a'
alias gco='git checkout'
alias gcb='git checkout -b'
alias gm='git merge'
alias gr='git rebase'
alias gst='git stash'
alias gstp='git stash pop'
alias gstl='git stash list'

###############################################################################
# Development Aliases
###############################################################################

# Docker shortcuts
if command -v docker &> /dev/null; then
    alias d='docker'
    alias dc='docker-compose'
    alias dps='docker ps'
    alias dpsa='docker ps -a'
    alias di='docker images'
    alias dex='docker exec -it'
    alias dlogs='docker logs -f'
fi

# Kubernetes shortcuts
if command -v kubectl &> /dev/null; then
    alias k='kubectl'
    alias kgp='kubectl get pods'
    alias kgs='kubectl get services'
    alias kgd='kubectl get deployments'
    alias kdp='kubectl describe pod'
    alias kl='kubectl logs -f'
fi

# Node.js / npm
if command -v npm &> /dev/null; then
    alias ni='npm install'
    alias nid='npm install --save-dev'
    alias nr='npm run'
    alias ns='npm start'
    alias nt='npm test'
    alias nb='npm run build'
fi

# Python
if command -v python3 &> /dev/null; then
    alias py='python3'
    alias python='python3'
    alias pip='pip3'
    alias venv='python3 -m venv'
fi

###############################################################################
# System Aliases
###############################################################################

# Disk usage
alias du='du -h'
alias df='df -h'

# Process management
alias psg='ps aux | grep -v grep | grep -i -e VSZ -e'
alias top='top -o %CPU'

# Network
alias ports='netstat -tulanp'
alias myip='curl -s ifconfig.me'
alias localip='hostname -I | awk "{print \$1}"'

###############################################################################
# Utility Aliases
###############################################################################

# Date & time
alias now='date +"%Y-%m-%d %H:%M:%S"'
alias timestamp='date +%s'

# Quick edits
alias edit='$EDITOR'
alias e='$EDITOR'

# Reload shell
alias reload='source ~/.bashrc 2>/dev/null || source ~/.zshrc'

# Clear screen
alias c='clear'
alias cls='clear'

# History
alias h='history'
alias hg='history | grep'

###############################################################################
# Enhanced Tools (if installed)
###############################################################################

# bat (better cat with syntax highlighting)
if command -v bat &> /dev/null; then
    alias cat='bat'
    alias catt='/bin/cat'  # Original cat
fi

# htop (better top)
if command -v htop &> /dev/null; then
    alias top='htop'
fi

# ncdu (disk usage analyzer)
if command -v ncdu &> /dev/null; then
    alias du='ncdu'
fi

###############################################################################
# Fun Aliases
###############################################################################

# Weather
if command -v curl &> /dev/null; then
    alias weather='curl wttr.in'
fi

###############################################################################
# Project-Specific Aliases
###############################################################################

# Add project-specific aliases below this line
# Example:
# alias serve='python -m http.server 8000'
