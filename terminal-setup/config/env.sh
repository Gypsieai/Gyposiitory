#!/usr/bin/env bash

###############################################################################
# Gyposiitory Terminal Environment - Environment Variables
#
# This file defines environment variables for the development environment.
# It is sourced by both bashrc and zshrc configurations.
###############################################################################

###############################################################################
# General Environment
###############################################################################

# Default editor
export EDITOR="vim"
export VISUAL="vim"

# Default pager
export PAGER="less"

# Language settings
export LANG="en_US.UTF-8"
export LC_ALL="en_US.UTF-8"

###############################################################################
# Development Environment
###############################################################################

# Project root directory
export GYPOSIITORY_ROOT="$HOME/Gyposiitory"

# Development mode (development, staging, production)
export DEV_ENV="${DEV_ENV:-development}"

# Enable colored output
export CLICOLOR=1
export COLORTERM=truecolor

# Grep colors
export GREP_COLOR='1;32'
export GREP_OPTIONS='--color=auto'

###############################################################################
# Language-Specific Environments
###############################################################################

# Node.js
export NODE_ENV="${NODE_ENV:-development}"

# Python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONUNBUFFERED=1

# Go
export GO111MODULE=on

# Rust
export RUST_BACKTRACE=1

###############################################################################
# Tool Configurations
###############################################################################

# Less options
export LESS='-R -F -X -i -M -W'

# FZF (fuzzy finder) options if installed
export FZF_DEFAULT_OPTS='--height 40% --layout=reverse --border'

# Bat (better cat) theme if installed
export BAT_THEME="TwoDark"

# Ripgrep config file
export RIPGREP_CONFIG_PATH="$HOME/.ripgreprc"

###############################################################################
# Path Additions
###############################################################################

# Custom scripts directory
export SCRIPTS_DIR="${GYPOSIITORY_ROOT}/terminal-setup/scripts"

# Add scripts to PATH if it exists
if [ -d "$SCRIPTS_DIR" ]; then
    export PATH="$SCRIPTS_DIR:$PATH"
fi

###############################################################################
# Security & Privacy
###############################################################################

# Don't save sensitive commands to history
export HISTIGNORE="*password*:*secret*:*token*:*api_key*"

# Secure file creation mask
umask 022

###############################################################################
# Performance & Debugging
###############################################################################

# Increase max open files (if allowed)
# ulimit -n 4096 2>/dev/null

# Debug mode (uncomment to enable verbose output)
# export DEBUG=1

###############################################################################
# Custom Environment Variables
###############################################################################

# Add your custom environment variables below this line
# Example:
# export MY_CUSTOM_VAR="value"
