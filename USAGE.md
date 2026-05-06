# sm-ai-toolkit Usage Guide

Your personal AI experimentation and productivity toolkit.

## 🎭 Role System

Switch Claude's context based on what you're working on.

### Available Roles

- **staff-engineer** - Strategic technical work, architecture, system design
- **on-call** - Incident response, debugging, quick fixes
- **code-analyst** - Code review, deep code analysis
- **staff-review** - Review others' work, provide feedback

### Quick Role Switching

```bash
# From any project directory
~/Documents/repos/sm-ai-toolkit/scripts/set-role.sh on-call

# This creates .claude/CLAUDE.md with the role context
# Then start Claude in that directory
```

### Optional: Add Aliases

Add to `~/.zshrc` or `~/.bashrc`:

```bash
# Quick access to toolkit
export AI_TOOLKIT="$HOME/Documents/repos/sm-ai-toolkit"

# Role switcher
alias set-role="$AI_TOOLKIT/scripts/set-role.sh"

# Quick jump to toolkit
alias aitk="cd $AI_TOOLKIT"
```

Then reload: `source ~/.zshrc`

Now you can:
```bash
cd ~/Documents/repos/temporal_pt/temporal-packaging
set-role on-call              # Set context for incident response
claude                        # Start with on-call mindset
```

---

## 🛠️ Skills

### workspace-manager

Manages multi-repo workspaces. See [skills/workspace-manager/SKILL.md](skills/workspace-manager/SKILL.md)

### Adding Your Own Skills

1. Create directory: `skills/my-skill/`
2. Add `SKILL.md` following [Agent Skills spec](https://agentskills.io/specification)
3. Optionally add scripts, references, assets
4. Skills are automatically available

---

## 📚 Knowledge Base

Personal learning notes in `knowledge/`:
- `salesforce_processes.md` - Process notes
- `salesforce_tools.md` - Tool documentation
- `team_conventions.md` - Team patterns
- `tribal_knowledge.md` - Undocumented knowledge

Add new learnings as you discover them!

---

## 🧪 Experimentation Workflow

1. **Try something new** - Add to appropriate directory
2. **Iterate** - Modify, improve based on what works
3. **Evolve** - Keep what's useful, delete what's not
4. **Share** - When mature, copy to:
   - `temporal-doctor` (team)
   - `ai-toolkit` (Salesforce-wide)

---

## 🎯 Example Workflows

### Starting a Shift as On-Call Engineer

```bash
cd ~/Documents/repos/workspaces/core-temporal
set-role on-call
claude
```

Now Claude has on-call context: focused on quick debugging, incident response.

### Deep Code Review

```bash
cd ~/Documents/repos/temporal_pt/temporal-packaging
set-role code-analyst
cursor .
```

Now Claude/Cursor is in code review mode: thorough, critical analysis.

### Strategic Architecture Work

```bash
cd ~/Documents/repos/workspaces/research
set-role staff-engineer
claude
```

Now Claude thinks at system level: architecture, scalability, trade-offs.

---

## 📝 Tips for Productivity

1. **Match role to task** - Context switching is powerful!
2. **Evolve roles** - Update role files as you learn what context works
3. **Document learnings** - Add to `knowledge/` as you discover things
4. **Build skills iteratively** - Start simple, add complexity as needed
5. **Share wins** - When something works well, share with team

---

## 🔄 Maintenance

### Backup Claude Config

```bash
./scripts/backup-claude-config.sh
```

### Restore Claude Config

```bash
./scripts/restore-claude-config.sh
```

---

## 🚀 Making This Your Own

This toolkit should **evolve with you**. Don't worry about:
- ❌ Perfect organization
- ❌ Following best practices
- ❌ Making it shareable

Focus on:
- ✅ What makes YOU productive
- ✅ What helps YOU learn
- ✅ What YOU actually use

Iterate, experiment, and build your personal AI operating system!
