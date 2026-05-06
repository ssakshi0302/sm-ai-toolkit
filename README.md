# sm-ai-toolkit

Personal AI toolkit for Claude Code, Cursor, and agent workflows. Contains skills, settings, rules, scripts, and templates for productivity and workflow automation.

## 🎯 Purpose

Experimental space for developing:
- 🛠️ Custom Agent Skills
- ⚙️ Claude/Cursor settings and configurations
- 📋 CLAUDE.md rules and organization patterns
- 📝 Document and code templates
- 🔧 Helper scripts and utilities

**Workflow:** Experiment here → Promote polished skills to `temporal-doctor` (team) or `ai-toolkit` (Salesforce shared)

## 📁 Structure

```
sm-ai-toolkit/
├── README.md
├── skills/          # Custom Agent Skills
├── settings/        # Claude/Cursor settings templates
├── rules/           # CLAUDE.md, AGENTS.md templates
├── templates/       # Document and code templates
└── scripts/         # Helper scripts and utilities
```

## 🚀 Usage

This repo is configured in `~/.claude/settings.json` to be available across **all workspaces**.

Access anywhere:
```bash
cd ~/Documents/repos/any-project
claude  # sm-ai-toolkit is automatically available
```

## 🛠️ Adding New Skills

Follow the [Agent Skills specification](https://agentskills.io/specification):

1. Create directory: `skills/skill-name/`
2. Add `SKILL.md` with YAML frontmatter + instructions
3. Optionally add `scripts/`, `references/`, `assets/`
4. Skills are automatically available after creation

**Example:**
```bash
mkdir -p skills/my-skill
cd skills/my-skill
# Create SKILL.md with frontmatter
```

## 📤 Sharing Skills

When a skill is mature and useful for others:

**For Temporal team:**
```bash
cp -r skills/skill-name ~/Documents/repos/temporal_pt/temporal-doctor/skills/
# Commit to temporal-doctor repo
```

**For broader sharing:**
```bash
# Create ai-toolkit repo in Salesforce GitHub
# Move skill there for cross-team discovery
```

## 📋 Version Control

Tracked on personal GitHub (private):
```bash
git remote add origin git@github.com:YOUR_USERNAME/sm-ai-toolkit.git
```

**Privacy:** Keep this repo private. Only share specific skills by copying them to team repos.
