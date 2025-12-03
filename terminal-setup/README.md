# Terminal Environment Setup

A comprehensive terminal environment configuration for development workflows. This setup includes shell configurations, aliases, functions, and scripts to enhance your command-line productivity.

## Features

- **Shell Configuration**: Pre-configured settings for both Bash and Zsh
- **Useful Aliases**: Common shortcuts for navigation, Git, Docker, and more
- **Helper Functions**: Utility functions for development tasks
- **Git Configuration**: Optimized Git settings and aliases
- **Development Tools**: Scripts to install modern CLI tools
- **Environment Variables**: Centralized environment configuration
- **Custom Prompt**: Enhanced prompt with Git branch information

## Quick Start

### Basic Setup (Recommended)

```bash
cd ~/Gyposiitory/terminal-setup
./setup.sh
```

This will:
- Configure your shell (auto-detects Bash or Zsh)
- Set up Git configuration
- Create backups of existing configuration files
- Source all aliases and functions

### Full Setup (with Tools Installation)

```bash
cd ~/Gyposiitory/terminal-setup
./setup.sh --full
```

This includes basic setup plus:
- Installation of modern CLI tools (ripgrep, fd, bat, etc.)
- Python 3 and development dependencies
- Additional utilities

### Activate the Configuration

After running setup, activate your new configuration:

```bash
# For Bash
source ~/.bashrc

# For Zsh
source ~/.zshrc

# Or simply restart your terminal
```

## What's Included

### Directory Structure

```
terminal-setup/
├── setup.sh                 # Main setup script
├── config/                  # Configuration files
│   ├── bashrc              # Bash configuration
│   ├── zshrc               # Zsh configuration
│   ├── env.sh              # Environment variables
│   ├── aliases.sh          # Shell aliases
│   └── functions.sh        # Shell functions
├── scripts/                # Utility scripts
│   ├── git-setup.sh        # Git configuration
│   └── install-tools.sh    # Development tools installer
└── README.md               # This file
```

### Configuration Files

#### `config/bashrc` & `config/zshrc`
- Shell options and history configuration
- Custom prompt with Git branch display
- Completion enhancements
- Integration with development tools

#### `config/env.sh`
- Environment variables
- PATH configuration
- Tool-specific settings
- Security configurations

#### `config/aliases.sh`
Includes aliases for:
- **Navigation**: `..`, `...`, `cdp` (cd to project)
- **File Operations**: `ll`, `la`, `lt` (tree view)
- **Git**: `gs` (status), `ga` (add), `gc` (commit), `gp` (push), etc.
- **Docker**: `d` (docker), `dc` (docker-compose), `dps`, etc.
- **Development**: `nr` (npm run), `py` (python3), etc.

#### `config/functions.sh`
Includes functions for:
- `mkcd DIR` - Create directory and cd into it
- `extract FILE` - Extract any archive format
- `backup FILE` - Create timestamped backup
- `killport PORT` - Kill process on specific port
- `serve [PORT]` - Start HTTP server
- `dev-info` - Show available commands
- And many more!

### Scripts

#### `setup.sh`
Main setup script with options:
- `--config-only` - Only setup configuration (default)
- `--full` - Full setup with tool installation
- `--shell SHELL` - Specify shell (bash/zsh)
- `--help` - Show help message

#### `scripts/git-setup.sh`
Configures Git with:
- Optimized core settings
- Color schemes
- Useful aliases
- Global `.gitignore`

#### `scripts/install-tools.sh`
Installs development tools:
- Essential tools (git, curl, wget, vim)
- Modern CLI tools (ripgrep, fd, bat, eza, htop, jq, fzf)
- Development languages (Python 3, Node.js via nvm)
- Optional tools (Docker, tmux, ncdu)

Options:
- `--essential` - Only essential tools
- `--modern` - Modern CLI tools
- `--languages` - Development languages
- `--optional` - Optional tools
- `--all` - Install everything (default)

## Usage Examples

### Using Aliases

```bash
# Navigation
..                  # Go up one directory
cdp                 # Go to project root

# File operations
ll                  # List files (long format)
la                  # List all files including hidden
search "pattern"    # Search for text in files

# Git shortcuts
gs                  # git status
ga .                # git add .
gcm "message"       # git commit -m "message"
gp                  # git push
gl                  # git log (pretty format)
```

### Using Functions

```bash
# Create and enter directory
mkcd my-new-project

# Extract any archive
extract archive.tar.gz

# Backup a file
backup important-file.txt

# Kill process on port
killport 3000

# Start HTTP server
serve 8000

# Show all available commands
dev-info
```

### Git Configuration

```bash
# View git configuration
git config --global --list

# Use git aliases
git lg              # Pretty log
git st              # Status
git unstage FILE    # Unstage file
git last            # Show last commit
git cleanup         # Remove merged branches
```

## Customization

### Adding Custom Aliases

Edit `config/aliases.sh` and add your aliases at the bottom:

```bash
# Project-specific aliases
alias serve='python -m http.server 8000'
alias deploy='./scripts/deploy.sh'
```

### Adding Custom Functions

Edit `config/functions.sh` and add your functions:

```bash
# Project-specific functions
project-build() {
    echo "Building project..."
    npm run build
}
```

### Adding Environment Variables

Edit `config/env.sh`:

```bash
# Custom environment variables
export MY_API_KEY="your-key-here"
export DATABASE_URL="postgresql://..."
```

### Modifying the Prompt

Edit the prompt section in `config/bashrc` or `config/zshrc`:

```bash
# In bashrc
PS1='\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]\$ '

# In zshrc
PROMPT='%F{green}%n@%m%f:%F{blue}%~%f%# '
```

## Troubleshooting

### Configuration Not Loading

1. Make sure you've run the setup script:
   ```bash
   ./setup.sh
   ```

2. Source your shell configuration:
   ```bash
   source ~/.bashrc  # or ~/.zshrc
   ```

3. Check if the configuration was added:
   ```bash
   grep "terminal-setup" ~/.bashrc
   ```

### Aliases Not Working

1. Verify the configuration is loaded:
   ```bash
   type dev-info
   ```

2. Check for syntax errors:
   ```bash
   bash -n config/aliases.sh
   ```

### Restoring Original Configuration

The setup script creates backups with timestamps:

```bash
# List backups
ls -la ~/.*backup*

# Restore from backup
cp ~/.bashrc.backup.YYYYMMDD_HHMMSS ~/.bashrc
```

## Uninstallation

To remove the terminal setup:

1. Edit your `~/.bashrc` or `~/.zshrc`
2. Remove the lines that source the terminal-setup configuration:
   ```bash
   # Remove these lines:
   # Gyposiitory terminal environment setup
   [ -f "/path/to/terminal-setup/config/bashrc" ] && source "/path/to/terminal-setup/config/bashrc"
   ```

3. Reload your shell:
   ```bash
   source ~/.bashrc  # or ~/.zshrc
   ```

## Requirements

- Bash 4.0+ or Zsh 5.0+
- Git (for version control features)
- Curl or Wget (for downloading tools)
- Sudo access (for tool installation with `--full` option)

## Compatibility

Tested on:
- Ubuntu 20.04+
- Debian 10+
- macOS 11+
- CentOS/RHEL 7+
- Arch Linux

## Contributing

To add new features or improvements:

1. Edit the relevant configuration file
2. Test your changes in a new shell session
3. Document your changes in this README
4. Commit with a clear message

## Tips & Best Practices

1. **Regular Updates**: Periodically update your configuration as you discover new workflows

2. **Custom Scripts**: Add project-specific scripts to `scripts/` directory

3. **Version Control**: Keep your customizations in the repository for easy syncing across machines

4. **Security**: Never commit sensitive data (API keys, passwords) to the repository

5. **Learning**: Type `dev-info` to see available commands and learn new shortcuts

6. **Documentation**: Document custom aliases and functions for team members

## Additional Resources

- [Bash Manual](https://www.gnu.org/software/bash/manual/)
- [Zsh Documentation](https://zsh.sourceforge.io/Doc/)
- [Git Documentation](https://git-scm.com/doc)
- [Modern Unix Tools](https://github.com/ibraheemdev/modern-unix)

## License

This terminal setup is part of the Gyposiitory project.

## Support

For issues or questions:
- Check this README first
- Review configuration files in `config/`
- Check script help: `./setup.sh --help`
- Review the main CLAUDE.md for project context

---

**Quick Reference Card**

```
Navigation:       ..  ...  cdp
Files:           ll  la  search
Git:             gs  ga  gc  gp  gl
Functions:       mkcd  extract  backup  killport  serve
Help:            dev-info
```

Enjoy your enhanced terminal experience! 🚀
