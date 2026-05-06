---
name: manage-context
description: Manage and validate CLAUDE.md system - add/remove roles, projects, context files, knowledge
---

# Manage Context System

## Commands

### `/manage-context validate`
Checks CLAUDE.md system follows principles:
1. Global CLAUDE.md < 250 lines
2. Each role has: When, Focus, Output Style sections
3. Boundaries section exists (NEVER/ALWAYS)
4. Uses @ navigation (not embedded content)
5. Workspace vs project knowledge properly separated

Reports violations with line references. Suggests fixes.

### `/manage-context add-role`
Adds role to `~/.claude/CLAUDE.md`.

Prompt for:
- Role name
- When to use
- Focus areas
- Output style

Or use template from `sm-ai-toolkit/rules/claude-md-system/roles/`.

### `/manage-context add-project`
Creates new project structure.

Prompt for:
- Name, path, type (code/research)
- Technologies, domains

Creates:
- `<path>/CLAUDE.md`
- `.claude/context/<domain>.md` (from workspace templates)
- Updates global CLAUDE.md

### `/manage-context add-context [domain]`
Adds context file to current project from workspace template or custom.

Options: monitoring, incidents, security, performance, api-design, database

### `/manage-context add-knowledge [topic]`
Adds knowledge to:
- Workspace: `sm-ai-toolkit/knowledge/` (cross-project)
- Project: `~/.claude/projects/<project>/memory/` (project-specific)

Ask user which location.

### `/manage-context review`
Lists:
- Active roles
- Projects
- Context files per project
- Knowledge files

---

## Validation Rules

When validating, check:

**Global CLAUDE.md**:
- Line count < 250
- Has sections: Identity, Roles, Output Standards, Boundaries
- Each role has `**When**:`, `**Focus**:`, `**Output Style**:`
- Boundaries have `### NEVER` and `### ALWAYS`
- Uses @ references not full content

**Project CLAUDE.md**:
- Line count < 100
- Points to context files with @
- Doesn't duplicate workspace knowledge

**Knowledge**:
- Salesforce tools → workspace
- Team conventions → workspace
- Project patterns → project memory

Output format:
```
✅ Item passes
⚠️ Item has issue (line X)
❌ Item fails

Recommendations:
- Specific fix
```

---

## Execution

1. Parse requested command
2. Read current files
3. Execute operation (validate/add/remove)
4. Update files
5. Report results
