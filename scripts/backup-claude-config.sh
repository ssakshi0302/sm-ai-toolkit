#!/bin/bash
# Backup Claude global configuration to sm-ai-toolkit

BACKUP_DIR="$HOME/Documents/repos/sm-ai-toolkit/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p "$BACKUP_DIR"

# Backup files
echo "Backing up Claude config..."
cp "$HOME/.claude/CLAUDE.md" "$BACKUP_DIR/"
cp "$HOME/.claude/KNOWLEDGE_GROWTH_GUIDE.md" "$BACKUP_DIR/"
cp -r "$HOME/.claude/skills" "$BACKUP_DIR/"

# Git commit
cd "$HOME/Documents/repos/sm-ai-toolkit"
git add backups/
git commit -m "Backup Claude config - $TIMESTAMP"

echo "✅ Backup complete!"
echo "Push with: cd ~/Documents/repos/sm-ai-toolkit && git push"
