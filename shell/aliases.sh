# Shell Aliases

# Hermes
alias hermes='$HOME/.hermes/hermes-agent/venv/bin/hermes'
alias hermes-restart='systemctl --user restart hermes-gateway'
alias restart-hermes='systemctl --user restart hermes-gateway'
alias wiki-sync="$HOME/.local/bin/wiki-sync"

# Claude secondary account
alias claude-work='CLAUDE_CONFIG_DIR="$HOME/.claude-work" claude'
