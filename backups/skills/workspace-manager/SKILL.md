---
name: workspace-manager
description: Creates and manages multi-repository workspaces with VS Code workspace files and Claude settings for seamless context across multiple repos. Use when setting up development environments, configuring multi-repo access, or organizing related repositories into workspaces. Supports both VS Code/Cursor and Claude CLI workflows.
license: MIT
compatibility: Requires Claude Code. Works with VS Code/Cursor.
metadata:
  author: sakshi-mehrotra
  version: "1.0"
---

# Workspace Manager

Manages multi-repository development workspaces by creating:
1. VS Code `.code-workspace` files for visual multi-repo navigation
2. Claude `.claude/settings.json` configurations for multi-repo context
3. User settings for globally common repositories

## When to Use

- Setting up new multi-repo workspaces
- Adding/removing repos from existing workspaces
- Updating workspace configurations
- Migrating from single-repo to multi-repo setup

## Workflow

### 1. Understand the Workspace Structure

Ask the user:
- What repos belong in this workspace?
- Are there common repos needed across ALL workspaces? (notes, shared tools, etc.)
- What's the primary use case for this workspace?
- Do they use VS Code/Cursor or pure CLI?

### 2. Create Workspace Configuration

**For VS Code/Cursor users:**
- Create `.code-workspace` file with all repo folders
- Create `.claude/settings.json` in one of the repos (or dedicated workspace folder)
- Configure `additionalDirectories` pointing to all workspace repos

**For CLI-only users:**
- Create `.claude/settings.json` in the primary repo or dedicated folder
- Configure `additionalDirectories` for all workspace repos

### 3. Configure Common Repos in User Settings

For repos needed everywhere (notes, shared tools):
```json
{
  "permissions": {
    "additionalDirectories": [
      "/path/to/notes",
      "/path/to/shared-tools"
    ],
    "allow": ["Read"]
  }
}
```

Edit `~/.claude/settings.json` (merge with existing, don't replace!)

### 4. Set Up Permissions

Pre-approve read/write to avoid permission prompts:
```json
{
  "permissions": {
    "additionalDirectories": ["/path/to/repo1", "/path/to/repo2"],
    "allow": [
      "Read",
      "Edit(/path/to/repo1/**)",
      "Edit(/path/to/repo2/**)"
    ]
  }
}
```

## VS Code Workspace File Format

```json
{
  "folders": [
    {
      "name": "Repo 1 Name",
      "path": "/absolute/path/to/repo1"
    },
    {
      "name": "Repo 2 Name", 
      "path": "/absolute/path/to/repo2"
    }
  ],
  "settings": {
    "files.exclude": {
      "**/.git": true,
      "**/node_modules": true
    }
  }
}
```

## Claude Settings File Format

```json
{
  "permissions": {
    "additionalDirectories": [
      "/absolute/path/to/repo1",
      "/absolute/path/to/repo2",
      "/absolute/path/to/repo3"
    ],
    "allow": [
      "Read",
      "Edit(/absolute/path/to/repo1/**)",
      "Edit(/absolute/path/to/repo2/**)",
      "Edit(/absolute/path/to/repo3/**)",
      "Bash(git *)"
    ]
  }
}
```

## Common Patterns

### Pattern 1: Core + Dependencies
**Use case:** Main repos that always work together (e.g., core + fedx repos)

Create workspace with:
- Core repositories
- All dependency repositories
- Common tools/scripts

### Pattern 2: Notes + Workspace
**Use case:** Keeping notes accessible in every workspace

Put notes in **user settings** (`~/.claude/settings.json`):
```json
{
  "permissions": {
    "additionalDirectories": ["/path/to/notes"]
  }
}
```

### Pattern 3: Nested Workspaces
**Use case:** Sample workers need access to core repos

Workspace A: Core repos only
Workspace B: Sample workers + all repos from Workspace A

Configure Workspace B's `additionalDirectories` to include both.

## Usage Examples

### Opening a Workspace

**In Cursor/VS Code:**
```bash
cursor /path/to/workspace.code-workspace
```

**In Claude CLI:**
```bash
cd /path/to/any/repo/in/workspace
claude
```
(Claude will load `.claude/settings.json` from the repo or parent directory)

### Updating a Workspace

1. Read existing workspace file or settings
2. Merge new repos with existing (don't replace!)
3. Update both `.code-workspace` and `.claude/settings.json` if needed

## Best Practices

1. **Use absolute paths** - Relative paths break across different starting locations
2. **Merge, don't replace** - Always read existing settings before updating
3. **Pre-approve permissions** - Add common operations to `allow` array
4. **Keep workspaces focused** - 5-15 repos is ideal; split larger groups
5. **Name workspaces clearly** - Use descriptive names (e.g., `core-temporal`, `mos-day2`)
6. **Document workspace purpose** - Add README or comments explaining what belongs

## Common Mistakes to Avoid

❌ Using relative paths in `additionalDirectories`
❌ Replacing entire settings files (loses user customizations)
❌ Forgetting to pre-approve Read/Edit permissions
❌ Creating too many tiny workspaces (context switching overhead)
❌ Including unrelated repos "just in case"

## Troubleshooting

**Issue:** Claude doesn't see repos in workspace
- Check `.claude/settings.json` has correct absolute paths
- Verify you started Claude from a directory that loads the settings
- Run `/hooks` to reload settings (or restart Claude)

**Issue:** Permission prompts for every operation
- Add operations to `allow` array in permissions
- Common: `"Read"`, `"Edit(/path/**)"`, `"Bash(git *)"`

**Issue:** Workspace doesn't open in Cursor
- Verify `.code-workspace` JSON is valid
- Check all paths exist and are absolute
- Ensure file has `.code-workspace` extension

## Related Files

See [references/workspace-examples.md](references/workspace-examples.md) for complete workspace configuration examples.
