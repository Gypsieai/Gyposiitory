#!/usr/bin/env bash

###############################################################################
# Development Tools Installation Script
#
# This script installs common development tools and utilities.
# Tools are installed only if not already present.
###############################################################################

set -e

# Colors for output
RED='\033[0;31m'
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

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo ""
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
    echo ""
}

###############################################################################
# Helper Functions
###############################################################################

is_installed() {
    command -v "$1" &> /dev/null
}

detect_package_manager() {
    if command -v apt-get &> /dev/null; then
        echo "apt"
    elif command -v yum &> /dev/null; then
        echo "yum"
    elif command -v dnf &> /dev/null; then
        echo "dnf"
    elif command -v brew &> /dev/null; then
        echo "brew"
    elif command -v pacman &> /dev/null; then
        echo "pacman"
    else
        echo "unknown"
    fi
}

install_with_package_manager() {
    local package=$1
    local pm=$(detect_package_manager)

    case $pm in
        apt)
            sudo apt-get update && sudo apt-get install -y "$package"
            ;;
        yum)
            sudo yum install -y "$package"
            ;;
        dnf)
            sudo dnf install -y "$package"
            ;;
        brew)
            brew install "$package"
            ;;
        pacman)
            sudo pacman -S --noconfirm "$package"
            ;;
        *)
            print_error "Unknown package manager. Please install $package manually."
            return 1
            ;;
    esac
}

###############################################################################
# Essential Tools Installation
###############################################################################

install_essential_tools() {
    print_header "Installing Essential Tools"

    # Git
    if ! is_installed git; then
        print_info "Installing git..."
        install_with_package_manager git
        print_success "Git installed"
    else
        print_info "Git already installed"
    fi

    # Curl
    if ! is_installed curl; then
        print_info "Installing curl..."
        install_with_package_manager curl
        print_success "Curl installed"
    else
        print_info "Curl already installed"
    fi

    # Wget
    if ! is_installed wget; then
        print_info "Installing wget..."
        install_with_package_manager wget
        print_success "Wget installed"
    else
        print_info "Wget already installed"
    fi

    # Vim
    if ! is_installed vim; then
        print_info "Installing vim..."
        install_with_package_manager vim
        print_success "Vim installed"
    else
        print_info "Vim already installed"
    fi
}

###############################################################################
# Modern CLI Tools Installation
###############################################################################

install_modern_cli_tools() {
    print_header "Installing Modern CLI Tools"

    # Ripgrep (better grep)
    if ! is_installed rg; then
        print_info "Installing ripgrep..."
        install_with_package_manager ripgrep || print_warning "Could not install ripgrep"
    else
        print_info "Ripgrep already installed"
    fi

    # Fd (better find)
    if ! is_installed fd; then
        print_info "Installing fd..."
        install_with_package_manager fd-find || install_with_package_manager fd || print_warning "Could not install fd"
    else
        print_info "Fd already installed"
    fi

    # Bat (better cat)
    if ! is_installed bat; then
        print_info "Installing bat..."
        install_with_package_manager bat || print_warning "Could not install bat"
    else
        print_info "Bat already installed"
    fi

    # Eza (better ls)
    if ! is_installed eza; then
        print_info "Installing eza..."
        install_with_package_manager eza || print_warning "Could not install eza"
    else
        print_info "Eza already installed"
    fi

    # Htop (better top)
    if ! is_installed htop; then
        print_info "Installing htop..."
        install_with_package_manager htop || print_warning "Could not install htop"
    else
        print_info "Htop already installed"
    fi

    # Tree
    if ! is_installed tree; then
        print_info "Installing tree..."
        install_with_package_manager tree || print_warning "Could not install tree"
    else
        print_info "Tree already installed"
    fi

    # JQ (JSON processor)
    if ! is_installed jq; then
        print_info "Installing jq..."
        install_with_package_manager jq || print_warning "Could not install jq"
    else
        print_info "Jq already installed"
    fi

    # Fzf (fuzzy finder)
    if ! is_installed fzf; then
        print_info "Installing fzf..."
        install_with_package_manager fzf || print_warning "Could not install fzf"
    else
        print_info "Fzf already installed"
    fi
}

###############################################################################
# Development Languages Installation
###############################################################################

install_development_languages() {
    print_header "Installing Development Languages"

    # Python3 and pip
    if ! is_installed python3; then
        print_info "Installing Python 3..."
        install_with_package_manager python3
        install_with_package_manager python3-pip
        print_success "Python 3 installed"
    else
        print_info "Python 3 already installed"
    fi

    # Node.js and npm
    if ! is_installed node; then
        print_info "Node.js not found. Consider installing nvm for Node.js management:"
        print_info "  curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash"
    else
        print_info "Node.js already installed: $(node --version)"
    fi
}

###############################################################################
# Optional Tools Installation
###############################################################################

install_optional_tools() {
    print_header "Installing Optional Tools"

    # Docker (check only, don't auto-install)
    if ! is_installed docker; then
        print_info "Docker not installed. To install, visit: https://docs.docker.com/get-docker/"
    else
        print_info "Docker already installed: $(docker --version)"
    fi

    # Docker Compose
    if ! is_installed docker-compose; then
        print_info "Docker Compose not installed."
    else
        print_info "Docker Compose already installed: $(docker-compose --version)"
    fi

    # Tmux
    if ! is_installed tmux; then
        print_info "Installing tmux..."
        install_with_package_manager tmux || print_warning "Could not install tmux"
    else
        print_info "Tmux already installed"
    fi

    # Ncdu (disk usage analyzer)
    if ! is_installed ncdu; then
        print_info "Installing ncdu..."
        install_with_package_manager ncdu || print_warning "Could not install ncdu"
    else
        print_info "Ncdu already installed"
    fi
}

###############################################################################
# Post-Installation Configuration
###############################################################################

post_install_setup() {
    print_header "Post-Installation Setup"

    # Create local bin directory
    mkdir -p "$HOME/.local/bin"
    print_info "Created ~/.local/bin directory"

    # Create development directory
    mkdir -p "$HOME/dev"
    print_info "Created ~/dev directory"

    print_success "Post-installation setup complete"
}

###############################################################################
# Installation Summary
###############################################################################

show_summary() {
    print_header "Installation Summary"

    echo "Installed Tools:"
    echo "==============="

    local tools=(
        "git" "curl" "wget" "vim"
        "rg:ripgrep" "fd" "bat" "eza" "htop" "tree" "jq" "fzf"
        "python3" "node" "docker" "docker-compose"
        "tmux" "ncdu"
    )

    for tool_entry in "${tools[@]}"; do
        IFS=':' read -r cmd display <<< "$tool_entry"
        display=${display:-$cmd}

        if is_installed "$cmd"; then
            echo -e "  ${GREEN}✓${NC} $display"
        else
            echo -e "  ${YELLOW}✗${NC} $display (not installed)"
        fi
    done

    echo ""
}

###############################################################################
# Main Execution
###############################################################################

show_help() {
    cat << EOF
Development Tools Installation Script

Usage: ./install-tools.sh [options]

Options:
    --essential    Install only essential tools (git, curl, wget, vim)
    --modern       Install modern CLI tools (ripgrep, fd, bat, etc.)
    --languages    Install development languages (Python, Node.js)
    --optional     Install optional tools (Docker, tmux, etc.)
    --all          Install all tools (default)
    --help         Show this help message

Examples:
    ./install-tools.sh --essential
    ./install-tools.sh --modern --languages
    ./install-tools.sh --all

EOF
}

main() {
    local install_all=true
    local install_essential=false
    local install_modern=false
    local install_languages=false
    local install_optional=false

    # Parse arguments
    while [ $# -gt 0 ]; do
        case $1 in
            --essential)
                install_all=false
                install_essential=true
                shift
                ;;
            --modern)
                install_all=false
                install_modern=true
                shift
                ;;
            --languages)
                install_all=false
                install_languages=true
                shift
                ;;
            --optional)
                install_all=false
                install_optional=true
                shift
                ;;
            --all)
                install_all=true
                shift
                ;;
            --help)
                show_help
                exit 0
                ;;
            *)
                print_error "Unknown option: $1"
                show_help
                exit 1
                ;;
        esac
    done

    print_header "Development Tools Installation"
    print_info "Package manager: $(detect_package_manager)"
    echo ""

    # Install based on options
    if [ "$install_all" = true ] || [ "$install_essential" = true ]; then
        install_essential_tools
    fi

    if [ "$install_all" = true ] || [ "$install_modern" = true ]; then
        install_modern_cli_tools
    fi

    if [ "$install_all" = true ] || [ "$install_languages" = true ]; then
        install_development_languages
    fi

    if [ "$install_all" = true ] || [ "$install_optional" = true ]; then
        install_optional_tools
    fi

    post_install_setup
    show_summary

    print_header "Installation Complete!"
    print_success "Development tools have been installed"
    print_info "You may need to restart your shell or run: source ~/.bashrc"
    echo ""
}

main "$@"
