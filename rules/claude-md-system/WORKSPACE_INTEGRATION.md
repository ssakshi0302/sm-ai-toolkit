# Workspace Integration for CLAUDE.md System

## Overview

The `sm-ai-toolkit` workspace provides reusable templates and patterns for the CLAUDE.md role-aware context system. This enables:

1. **Consistent organization** across all projects
2. **Quick project setup** using tested templates
3. **Centralized improvements** that benefit all projects
4. **Easy sharing** of patterns with team members

## How It Works

### Workspace Setup

The `sm-ai-toolkit` repo is configured in `~/.claude/settings.json` to be available across all Claude sessions:

```json
{
  "workspaces": {
    "sm-ai-toolkit": "/Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit"
  }
}
```

This means **any Claude session** can access templates from sm-ai-toolkit, regardless of which project directory you're in.

### Template Organization

```
sm-ai-toolkit/rules/claude-md-system/
├── roles/                    # Role definitions
│   ├── staff-engineer.md
│   ├── code-analyst.md
│   ├── on-call.md
│   └── tech-lead.md
├── context-templates/        # Domain context templates
│   ├── monitoring.md
│   ├── incidents.md
│   ├── security.md
│   └── performance.md
├── memory-templates/         # Memory file templates
│   ├── salesforce_tools.md
│   ├── temporal_patterns.md
│   └── team_conventions.md
└── project-templates/        # Full project setups
    ├── code-project/
    └── research-project/
```

## Usage Patterns

### Pattern 1: Add Role to Global Config

**From any directory:**
```
/manage-context add-role

> Which role template?
> 1. staff-engineer (from workspace)
> 2. code-analyst (from workspace)
> 3. on-call (from workspace)
> 4. tech-lead (from workspace)
> 5. Custom role

You: 2

> ✅ Added Code Analyst role to ~/.claude/CLAUDE.md (from workspace template)
```

**Behind the scenes:**
1. Skill reads `sm-ai-toolkit/rules/claude-md-system/roles/code-analyst.md`
2. Inserts content into `~/.claude/CLAUDE.md`
3. No copying needed - templates stay in workspace

### Pattern 2: Add Context to Current Project

**From project directory:**
```
cd ~/Documents/repos/my-api-project
/manage-context add-context security

> Use template from workspace? (y/n): y

> ✅ Copied security template to .claude/context/security.md
> Customize it for your project's specific security patterns.
```

**Behind the scenes:**
1. Skill copies `sm-ai-toolkit/rules/claude-md-system/context-templates/security.md`
2. Places it in current project's `.claude/context/`
3. You customize the copy for this project

### Pattern 3: Bootstrap New Project

**From any directory:**
```
/manage-context add-project

> Project name: New API Service
> Path: ~/Documents/repos/new-api-service
> Type: code
> Use workspace templates? (y/n): y
> Domains: api-design, security, performance

> ✅ Created project structure using workspace templates
```

**Behind the scenes:**
1. Creates project directory structure
2. Copies `project-templates/code-project/CLAUDE.md` template
3. Copies requested context templates from workspace
4. Customizes with project-specific info
5. Updates global CLAUDE.md

## Benefits

### 1. Consistency
All projects follow the same organizational pattern because they use the same templates.

### 2. Improvements Propagate
When you improve a template in sm-ai-toolkit:
- Future projects get the improved version
- Existing projects can update by copying new template

### 3. No Duplication
Role definitions stay in one place (workspace) and are referenced by global CLAUDE.md.

### 4. Easy Sharing
Share a template with a teammate:
```bash
# They add your workspace
echo '{"workspaces": {"sm-ai-toolkit": "/path/to/your/sm-ai-toolkit"}}' \
  >> ~/.claude/settings.json

# Now they can use your templates
/manage-context add-role  # Shows your role templates
```

## Workflow Example

### Setting Up 3 New Projects

**Old way (manual):**
1. Create CLAUDE.md for project A (30 min)
2. Create context files (30 min)
3. Repeat for project B (30 min)
4. Repeat for project C (30 min)
**Total: 3 hours**

**New way (workspace-based):**
1. Run `/manage-context add-project` for A (5 min, uses templates)
2. Run `/manage-context add-project` for B (5 min, uses templates)
3. Run `/manage-context add-project` for C (5 min, uses templates)
**Total: 15 minutes**

### Improving a Role Definition

**Old way:**
1. Edit role in project A
2. Copy to project B
3. Copy to project C
4. Projects A, B, C now diverge over time

**New way:**
1. Edit `sm-ai-toolkit/rules/claude-md-system/roles/staff-engineer.md` once
2. All future projects get improved version
3. Existing projects can update if needed
4. Single source of truth

## Directory Structure After Workspace Integration

```
~/.claude/
├── CLAUDE.md                    # References role templates in workspace
├── settings.json                # Configures sm-ai-toolkit workspace
└── skills/
    └── manage-context.md        # Uses workspace templates

~/Documents/repos/sm-ai-toolkit/ # WORKSPACE (available everywhere)
└── rules/claude-md-system/
    ├── roles/                   # Role templates
    ├── context-templates/       # Context templates
    ├── memory-templates/        # Memory templates
    └── project-templates/       # Project templates

~/Documents/repos/project-a/     # Uses templates from workspace
├── CLAUDE.md
└── .claude/context/
    ├── security.md              # Copied from workspace template
    └── performance.md           # Copied from workspace template

~/Documents/repos/project-b/     # Uses templates from workspace
├── CLAUDE.md
└── .claude/context/
    └── monitoring.md            # Copied from workspace template
```

## Maintenance

### When to Update Workspace Templates

Update templates in `sm-ai-toolkit` when you:
- Discover a better way to structure context
- Add a new reusable role
- Find a pattern worth sharing across projects
- Want to improve all future projects

### When to Customize in Project

Customize the **copied** context files in each project when:
- Project has unique domain requirements
- Specific tools or patterns for this project
- Project-specific conventions

**Rule of thumb**: 
- **Generic patterns** → sm-ai-toolkit workspace template
- **Project-specific details** → project's `.claude/context/` files

---

## Summary

The workspace integration makes your CLAUDE.md system:
- ✅ **Faster** - Bootstrap projects in minutes
- ✅ **Consistent** - Same structure everywhere
- ✅ **Maintainable** - Update once, benefit everywhere
- ✅ **Shareable** - Easy for team to adopt
- ✅ **Scalable** - Add projects without reinventing organization

**Next**: Try creating a new project with `/manage-context add-project` and see how much faster it is!
