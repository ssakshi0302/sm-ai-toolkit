#!/bin/bash
# Quick role switcher for Claude context

ROLES_DIR="$HOME/Documents/repos/sm-ai-toolkit/rules/claude-md-system/roles"
TARGET="$PWD/.claude/CLAUDE.md"

if [ "$1" == "" ]; then
    echo "Available roles:"
    ls -1 "$ROLES_DIR" | sed 's/.md$//' | sed 's/^/  - /'
    echo ""
    echo "Usage: ./set-role.sh <role-name>"
    echo "Example: ./set-role.sh on-call"
    exit 0
fi

ROLE_FILE="$ROLES_DIR/$1.md"

if [ ! -f "$ROLE_FILE" ]; then
    echo "❌ Role '$1' not found"
    echo "Available roles:"
    ls -1 "$ROLES_DIR" | sed 's/.md$//' | sed 's/^/  - /'
    exit 1
fi

# Create .claude directory if needed
mkdir -p .claude

# Copy role to CLAUDE.md
cp "$ROLE_FILE" "$TARGET"

echo "✅ Role set to: $1"
echo "📍 Location: $TARGET"
echo ""
echo "Start Claude in this directory to use this role context."
