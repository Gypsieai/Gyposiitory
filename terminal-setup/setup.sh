#!/usr/bin/env bash

###############################################################################
# Terminal Environment Setup Script
#
# This script configures a comprehensive development terminal environment
# including shell configuration, aliases, environment variables, and tools.
#
# Usage: ./setup.sh [options]
#   Options:
#     --full        Full setup including tool installation
#     --config-only Only setup configuration files (default)
#     --shell SHELL Specify shell (bash/zsh, default: auto-detect)
#     --help        Show this help message
###############################################################################

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="${SCRIPT_DIR}/config"
SCRIPTS_DIR="${SCRIPT_DIR}/scripts"

# Default options
FULL_SETUP=false
CONFIG_ONLY=true
TARGET_SHELL=""

###############################################################################
# Helper Functions
###############################################################################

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

show_help() {
    cat << EOF
Terminal Environment Setup Script

Usage: ./setup.sh [options]

Options:
    --full          Full setup including development tool installation
    --config-only   Only setup configuration files (default)
    --shell SHELL   Specify shell to configure (bash/zsh)
    --help          Show this help message

Examples:
    ./setup.sh                    # Basic configuration setup
    ./setup.sh --full             # Full setup with tools
    ./setup.sh --shell zsh        # Setup for zsh specifically

EOF
}

detect_shell() {
    if [ -n "$TARGET_SHELL" ]; then
        echo "$TARGET_SHELL"
        return
    fi

    if [ -n "$SHELL" ]; then
        basename "$SHELL"
    else
        echo "bash"
    fi
}

backup_file() {
    local file=$1
    if [ -f "$file" ]; then
        local backup="${file}.backup.$(date +%Y%m%d_%H%M%S)"
        cp "$file" "$backup"
        print_info "Backed up $file to $backup"
    fi
}

###############################################################################
# Setup Functions
###############################################################################

setup_shell_config() {
    print_header "Setting up Shell Configuration"

    local shell=$(detect_shell)
    print_info "Detected/selected shell: $shell"

    case $shell in
        bash)
            setup_bash
            ;;
        zsh)
            setup_zsh
            ;;
        *)
            print_warning "Unsupported shell: $shell. Defaulting to bash."
            setup_bash
            ;;
    esac
}

setup_bash() {
    print_info "Configuring Bash..."

    local bashrc="$HOME/.bashrc"
    local bash_profile="$HOME/.bash_profile"

    # Backup existing files
    backup_file "$bashrc"
    backup_file "$bash_profile"

    # Source our configuration from .bashrc
    local source_line="[ -f \"${CONFIG_DIR}/bashrc\" ] && source \"${CONFIG_DIR}/bashrc\""

    if [ -f "$bashrc" ]; then
        if ! grep -q "terminal-setup/config/bashrc" "$bashrc"; then
            echo "" >> "$bashrc"
            echo "# Gyposiitory terminal environment setup" >> "$bashrc"
            echo "$source_line" >> "$bashrc"
            print_success "Added terminal setup to $bashrc"
        else
            print_info "Terminal setup already configured in $bashrc"
        fi
    else
        echo "$source_line" > "$bashrc"
        print_success "Created $bashrc with terminal setup"
    fi

    # Ensure .bash_profile sources .bashrc
    if [ -f "$bash_profile" ]; then
        if ! grep -q ".bashrc" "$bash_profile"; then
            echo "" >> "$bash_profile"
            echo "[ -f ~/.bashrc ] && source ~/.bashrc" >> "$bash_profile"
        fi
    fi
}

setup_zsh() {
    print_info "Configuring Zsh..."

    local zshrc="$HOME/.zshrc"

    # Backup existing file
    backup_file "$zshrc"

    # Source our configuration from .zshrc
    local source_line="[ -f \"${CONFIG_DIR}/zshrc\" ] && source \"${CONFIG_DIR}/zshrc\""

    if [ -f "$zshrc" ]; then
        if ! grep -q "terminal-setup/config/zshrc" "$zshrc"; then
            echo "" >> "$zshrc"
            echo "# Gyposiitory terminal environment setup" >> "$zshrc"
            echo "$source_line" >> "$zshrc"
            print_success "Added terminal setup to $zshrc"
        else
            print_info "Terminal setup already configured in $zshrc"
        fi
    else
        echo "$source_line" > "$zshrc"
        print_success "Created $zshrc with terminal setup"
    fi
}

setup_git_config() {
    print_header "Setting up Git Configuration"

    if [ -f "${SCRIPTS_DIR}/git-setup.sh" ]; then
        bash "${SCRIPTS_DIR}/git-setup.sh"
    else
        print_warning "Git setup script not found"
    fi
}

install_dev_tools() {
    print_header "Installing Development Tools"

    if [ -f "${SCRIPTS_DIR}/install-tools.sh" ]; then
        bash "${SCRIPTS_DIR}/install-tools.sh"
    else
        print_warning "Tool installation script not found"
    fi
}

verify_setup() {
    print_header "Verifying Setup"

    local shell=$(detect_shell)
    local config_file=""

    case $shell in
        bash)
            config_file="$HOME/.bashrc"
            ;;
        zsh)
            config_file="$HOME/.zshrc"
            ;;
    esac

    if [ -f "$config_file" ] && grep -q "terminal-setup" "$config_file"; then
        print_success "Shell configuration verified"
    else
        print_error "Shell configuration verification failed"
        return 1
    fi

    if [ -f "${CONFIG_DIR}/bashrc" ] || [ -f "${CONFIG_DIR}/zshrc" ]; then
        print_success "Configuration files present"
    else
        print_error "Configuration files missing"
        return 1
    fi

    print_success "Setup verification complete"
}

###############################################################################
# Main Execution
###############################################################################

parse_args() {
    while [ $# -gt 0 ]; do
        case $1 in
            --full)
                FULL_SETUP=true
                CONFIG_ONLY=false
                shift
                ;;
            --config-only)
                CONFIG_ONLY=true
                FULL_SETUP=false
                shift
                ;;
            --shell)
                TARGET_SHELL="$2"
                shift 2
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
}

main() {
    parse_args "$@"

    print_header "Gyposiitory Terminal Environment Setup"
    print_info "Starting setup process..."

    # Always setup shell configuration
    setup_shell_config

    # Setup git configuration
    setup_git_config

    # Install tools if requested
    if [ "$FULL_SETUP" = true ]; then
        install_dev_tools
    fi

    # Verify setup
    verify_setup

    print_header "Setup Complete!"
    print_success "Terminal environment has been configured"
    print_info ""
    print_info "Next steps:"
    print_info "  1. Reload your shell: source ~/.$(detect_shell)rc"
    print_info "  2. Or restart your terminal"
    print_info "  3. Run 'dev-info' to see available aliases and functions"
    print_info ""
}

main "$@"
