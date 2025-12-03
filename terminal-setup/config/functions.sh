#!/usr/bin/env bash

###############################################################################
# Gyposiitory Terminal Environment - Functions
#
# This file defines useful shell functions for development tasks.
# It is sourced by both bashrc and zshrc configurations.
###############################################################################

###############################################################################
# Information & Help Functions
###############################################################################

# Display information about available aliases and functions
dev-info() {
    cat << 'EOF'
╔══════════════════════════════════════════════════════════════════════════╗
║              Gyposiitory Development Environment                         ║
╚══════════════════════════════════════════════════════════════════════════╝

NAVIGATION ALIASES:
  ..        - Go up one directory
  ...       - Go up two directories
  cdp/cdr   - Go to project root

FILE OPERATIONS:
  ll        - List files (long format)
  la        - List all files including hidden
  lt        - List files in tree format
  search    - Search for text in files (ripgrep/grep)

GIT SHORTCUTS:
  gs        - git status
  ga        - git add
  gc        - git commit
  gp        - git push
  gpl       - git pull
  gl        - git log (pretty format)
  gco       - git checkout
  gcb       - git checkout -b (new branch)

USEFUL FUNCTIONS:
  mkcd DIR          - Create directory and cd into it
  extract FILE      - Extract any archive file
  backup FILE       - Create a backup of a file
  ports             - Show open ports
  myip              - Show public IP address
  weather [CITY]    - Show weather forecast
  dev-info          - Show this help message

DEVELOPMENT:
  nr SCRIPT         - npm run SCRIPT
  py                - python3
  d                 - docker
  dc                - docker-compose
  k                 - kubectl

For more aliases, check: terminal-setup/config/aliases.sh
For more functions, check: terminal-setup/config/functions.sh

EOF
}

###############################################################################
# Navigation & File Management
###############################################################################

# Create directory and cd into it
mkcd() {
    if [ -z "$1" ]; then
        echo "Usage: mkcd <directory>"
        return 1
    fi
    mkdir -p "$1" && cd "$1"
}

# Go up n directories
up() {
    local levels=${1:-1}
    local path=""
    for ((i=0; i<levels; i++)); do
        path="../$path"
    done
    cd "$path" || return
}

# Create a backup of a file
backup() {
    if [ -z "$1" ]; then
        echo "Usage: backup <file>"
        return 1
    fi
    local file="$1"
    local backup_name="${file}.backup.$(date +%Y%m%d_%H%M%S)"
    cp "$file" "$backup_name"
    echo "Backup created: $backup_name"
}

###############################################################################
# Archive Extraction
###############################################################################

# Extract any archive
extract() {
    if [ -z "$1" ]; then
        echo "Usage: extract <archive_file>"
        return 1
    fi

    if [ ! -f "$1" ]; then
        echo "Error: '$1' is not a valid file"
        return 1
    fi

    case "$1" in
        *.tar.bz2)   tar xjf "$1"     ;;
        *.tar.gz)    tar xzf "$1"     ;;
        *.tar.xz)    tar xJf "$1"     ;;
        *.bz2)       bunzip2 "$1"     ;;
        *.rar)       unrar x "$1"     ;;
        *.gz)        gunzip "$1"      ;;
        *.tar)       tar xf "$1"      ;;
        *.tbz2)      tar xjf "$1"     ;;
        *.tgz)       tar xzf "$1"     ;;
        *.zip)       unzip "$1"       ;;
        *.Z)         uncompress "$1"  ;;
        *.7z)        7z x "$1"        ;;
        *)           echo "Error: '$1' cannot be extracted via extract()" ;;
    esac
}

###############################################################################
# Git Helper Functions
###############################################################################

# Git commit with conventional commit format
gcom() {
    local type="$1"
    local message="$2"

    if [ -z "$type" ] || [ -z "$message" ]; then
        echo "Usage: gcom <type> <message>"
        echo "Types: feat, fix, docs, style, refactor, test, chore"
        return 1
    fi

    git commit -m "${type}: ${message}"
}

# Create a new git branch and switch to it
gnb() {
    if [ -z "$1" ]; then
        echo "Usage: gnb <branch-name>"
        return 1
    fi
    git checkout -b "$1"
}

# Delete local branches that have been merged
gclean() {
    echo "Cleaning up merged branches..."
    git branch --merged | grep -v "\*" | grep -v "main" | grep -v "master" | xargs -n 1 git branch -d
}

# Show git log with detailed stats
glog() {
    local count=${1:-10}
    git log --stat --max-count="$count"
}

# Show files changed in last commit
glast() {
    git diff --name-only HEAD~1 HEAD
}

###############################################################################
# Development Helper Functions
###############################################################################

# Find and kill process by port
killport() {
    if [ -z "$1" ]; then
        echo "Usage: killport <port>"
        return 1
    fi
    local pid=$(lsof -ti:$1)
    if [ -n "$pid" ]; then
        kill -9 "$pid"
        echo "Killed process on port $1 (PID: $pid)"
    else
        echo "No process found on port $1"
    fi
}

# Create a simple HTTP server
serve() {
    local port=${1:-8000}
    if command -v python3 &> /dev/null; then
        echo "Starting HTTP server on port $port..."
        python3 -m http.server "$port"
    elif command -v python &> /dev/null; then
        echo "Starting HTTP server on port $port..."
        python -m SimpleHTTPServer "$port"
    else
        echo "Error: Python not found"
        return 1
    fi
}

# Quick file search
qf() {
    if [ -z "$1" ]; then
        echo "Usage: qf <filename_pattern>"
        return 1
    fi
    find . -iname "*$1*" 2>/dev/null
}

# Quick content search
qg() {
    if [ -z "$1" ]; then
        echo "Usage: qg <search_pattern>"
        return 1
    fi
    if command -v rg &> /dev/null; then
        rg -i "$1"
    else
        grep -r -i "$1" .
    fi
}

###############################################################################
# System Information Functions
###############################################################################

# Show disk usage of current directory
duh() {
    du -h --max-depth=1 | sort -hr
}

# Show system information
sysinfo() {
    echo "System Information:"
    echo "=================="
    echo "Hostname: $(hostname)"
    echo "OS: $(uname -s)"
    echo "Kernel: $(uname -r)"
    echo "Architecture: $(uname -m)"
    echo "Uptime: $(uptime -p 2>/dev/null || uptime)"
    echo ""
    echo "CPU Info:"
    grep "model name" /proc/cpuinfo | head -1 | cut -d: -f2 | xargs
    echo ""
    echo "Memory Usage:"
    free -h
    echo ""
    echo "Disk Usage:"
    df -h | grep -v tmpfs | grep -v devtmpfs
}

###############################################################################
# Docker Helper Functions
###############################################################################

# Docker cleanup
docker-clean() {
    if ! command -v docker &> /dev/null; then
        echo "Docker not found"
        return 1
    fi

    echo "Removing stopped containers..."
    docker container prune -f

    echo "Removing unused images..."
    docker image prune -f

    echo "Removing unused volumes..."
    docker volume prune -f

    echo "Removing unused networks..."
    docker network prune -f

    echo "Docker cleanup complete!"
}

# Docker shell into container
dsh() {
    if [ -z "$1" ]; then
        echo "Usage: dsh <container_name_or_id>"
        return 1
    fi
    docker exec -it "$1" /bin/sh -c "bash || sh"
}

###############################################################################
# Network Functions
###############################################################################

# Check if a port is open
port-check() {
    if [ -z "$1" ]; then
        echo "Usage: port-check <port>"
        return 1
    fi
    nc -zv localhost "$1" 2>&1 | grep -q succeeded && echo "Port $1 is open" || echo "Port $1 is closed"
}

# Get public IP
publicip() {
    curl -s ifconfig.me
    echo ""
}

# Get local IP
localip() {
    hostname -I | awk '{print $1}'
}

###############################################################################
# Miscellaneous Functions
###############################################################################

# Generate a random password
genpass() {
    local length=${1:-16}
    openssl rand -base64 "$length" | tr -d "=+/" | cut -c1-"$length"
}

# Create a timestamped file
timestamp-file() {
    local filename="${1:-note}"
    local extension="${2:-txt}"
    local timestamp=$(date +%Y%m%d_%H%M%S)
    local full_name="${filename}_${timestamp}.${extension}"
    touch "$full_name"
    echo "Created: $full_name"
}

# Show directory tree
tree() {
    local depth=${1:-2}
    if command -v tree &> /dev/null; then
        command tree -L "$depth" -C
    else
        find . -maxdepth "$depth" | sed 's|[^/]*/| |g'
    fi
}

###############################################################################
# Project-Specific Functions
###############################################################################

# Add project-specific functions below this line
# Example:
# project-build() {
#     echo "Building project..."
# }
