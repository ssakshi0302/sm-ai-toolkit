# Claude Config Backups

Backups of your global Claude configuration from `~/.claude/`.

## Backup

```bash
~/Documents/repos/sm-ai-toolkit/scripts/backup-claude-config.sh
```

Copies from `~/.claude/` to here, commits to git.

## Restore (New Machine)

```bash
~/Documents/repos/sm-ai-toolkit/scripts/restore-claude-config.sh
```

Copies from here to `~/.claude/`.

## When to Backup

- After adding/changing roles
- After updating manage-context skill
- Weekly (or set cron)

## Files Backed Up

- `CLAUDE.md` - Global roles and standards
- `KNOWLEDGE_GROWTH_GUIDE.md` - How to use system
- `skills/` - Global skills (manage-context, etc.)
