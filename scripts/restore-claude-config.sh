#!/bin/bash
# Restore Claude global configuration from sm-ai-toolkit

BACKUP_DIR="$HOME/Documents/repos/sm-ai-toolkit/backups"

if [ ! -d "$BACKUP_DIR" ]; then
    echo "❌ No backups found at $BACKUP_DIR"
    exit 1
fi

echo "Restoring Claude config..."
cp "$BACKUP_DIR/CLAUDE.md" "$HOME/.claude/"
cp "$BACKUP_DIR/KNOWLEDGE_GROWTH_GUIDE.md" "$HOME/.claude/"
cp -r "$BACKUP_DIR/skills" "$HOME/.claude/"

echo "✅ Restore complete!"
