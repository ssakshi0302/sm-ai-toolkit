# Skills vs Commands vs Plugins

## Quick Reference

| Type | What It Is | When to Use | Examples |
|------|-----------|-------------|----------|
| **Skill** | Markdown instructions Claude follows | Workflows, guides, decision frameworks | `manage-context`, `brainstorming`, `tdd` |
| **Command** | Built-in CLI command | Never (can't create custom ones) | `/help`, `/clear`, `/config` |
| **Plugin** | MCP server with executable code | Complex operations, external integrations, performance-critical | `gus`, `slack`, `search` |

---

## Detailed Breakdown

### Skills (Markdown-based)

**What**: A `.md` file with YAML frontmatter containing instructions that Claude reads and follows.

**Location**: 
- Global: `~/.claude/skills/`
- Workspace: `sm-ai-toolkit/skills/`
- Project: `<project>/.claude/skills/`

**Format**:
```markdown
---
name: my-skill
description: What this skill does
---

# Instructions

When invoked, do X, then Y, then Z...
```

**How it works**:
1. User types `/my-skill`
2. Skill tool loads the markdown file
3. Claude reads the instructions
4. Claude interprets and follows the workflow

**Pros**:
- ✅ Easy to create (just markdown)
- ✅ Easy to modify (edit text file)
- ✅ Flexible (natural language instructions)
- ✅ No coding required
- ✅ Good for workflows and decision trees

**Cons**:
- ❌ Claude does all the work (slower)
- ❌ No guaranteed execution (Claude interprets)
- ❌ Can't access external systems directly
- ❌ Limited by Claude's tool access

**Use When**:
- Documenting a workflow or process
- Creating decision frameworks
- Guiding Claude through complex reasoning
- Prototyping before building a plugin
- Teaching Claude a repeatable pattern

**Examples**:
- `brainstorming` - Guides Claude through ideation process
- `systematic-debugging` - Structured debugging approach
- `manage-context` - Instructions for managing CLAUDE.md system
- `test-driven-development` - TDD workflow

---

### Commands (Built-in)

**What**: Native CLI commands built into Claude Code harness.

**Examples**: `/help`, `/clear`, `/config`, `/model`

**How it works**:
1. User types `/command`
2. Claude Code harness intercepts it
3. Executes built-in functionality

**Important**: **You cannot create custom commands.** They're part of the core Claude Code system.

**Use When**: Never (for custom functionality). Use skills or plugins instead.

---

### Plugins (MCP Servers)

**What**: Model Context Protocol servers - actual executable code (Python, Node.js) that provides tools to Claude.

**Location**:
- Installed via Claude Code plugin system
- Configured in `~/.claude/settings.json`

**How it works**:
1. Plugin runs as a separate process
2. Exposes tools via MCP protocol
3. Claude calls tools like `mcp__plugin_name__tool_name`
4. Plugin executes code and returns results

**Pros**:
- ✅ Fast execution (compiled code)
- ✅ Reliable (deterministic)
- ✅ Can access external systems (APIs, databases)
- ✅ Can maintain state
- ✅ Rich functionality

**Cons**:
- ❌ Requires coding (Python/Node.js)
- ❌ More complex to build and maintain
- ❌ Requires MCP server setup
- ❌ Debugging is harder

**Use When**:
- Integrating with external systems (Slack, GUS, GitHub)
- Performance-critical operations
- Complex data processing
- Need guaranteed execution
- Building something for team use

**Examples**:
- `gus` plugin - Integrates with Salesforce GUS system
- `slack` plugin - Reads/writes Slack messages
- `search` plugin - Searches codebases and docs
- `google-workspace` plugin - Accesses Google Docs, Gmail, etc.

---

## Decision Tree

```
Do you need custom functionality?
│
├─ NO → Use built-in commands (/help, /config, etc.)
│
└─ YES → Continue...
    │
    Is it a workflow/guide/decision framework?
    │
    ├─ YES → Use a SKILL
    │   └─ Create markdown file in skills/
    │
    └─ NO → Continue...
        │
        Does it need to:
        - Integrate with external systems?
        - Execute complex logic fast?
        - Be used by multiple people?
        │
        ├─ YES → Build a PLUGIN (MCP Server)
        │   └─ Write Python/Node.js code
        │
        └─ NO → Use a SKILL (start simple)
            └─ Can always upgrade to plugin later
```

---

## Current Status: `manage-context`

### What It Is Now
**Skill** - Markdown file at `~/.claude/skills/manage-context.md`

Contains instructions for:
- Adding/removing roles
- Adding/removing projects
- Managing context files
- Organizing memory

### How It Works Now
1. User types `/manage-context add-role`
2. Claude reads the skill instructions
3. Claude prompts user for input
4. Claude manually creates/edits files using Edit/Write tools
5. Claude confirms completion

### Should It Be a Plugin?

**Eventually, YES** - Here's why:

**Current (Skill) Limitations**:
- Claude does all file operations manually (slow)
- Each invocation re-reads instructions
- User prompting is manual
- No validation of file operations
- Can't guarantee consistency

**As a Plugin, It Would**:
- Execute file operations instantly
- Have persistent state (knows what's configured)
- Validate operations (check if role already exists, etc.)
- Provide better UX (interactive menus)
- Be more reliable

**Recommendation**:
1. **Now**: Keep as skill (prototyping phase)
2. **After you use it 10+ times**: Evaluate if plugin is worth it
3. **When to build plugin**: When you want to share with team or need reliability

---

## Upgrade Path: Skill → Plugin

### Phase 1: Prototype as Skill ✅ (Current)
- Create markdown skill
- Test workflow
- Iterate on instructions
- Validate usefulness

### Phase 2: Evaluate
After using it regularly, ask:
- Do I use this often enough to justify a plugin?
- Do I need faster/more reliable execution?
- Would team members benefit from this?
- Are the operations complex enough to need code?

### Phase 3: Build Plugin (If Yes)
Structure:
```
sm-ai-toolkit/plugins/context-manager/
├── pyproject.toml
├── src/
│   └── context_manager/
│       ├── __init__.py
│       ├── server.py           # MCP server
│       ├── operations.py       # File operations
│       └── templates.py        # Template handling
└── README.md
```

Tools to expose:
- `add_role` - Add role to global config
- `add_project` - Create new project structure
- `add_context` - Add context to current project
- `add_knowledge` - Add to memory system
- `review_config` - Show current configuration

---

## Examples of Each Type

### Skill Examples (Good Use Cases)

**brainstorming.md**
```markdown
---
name: brainstorming
description: Structured ideation process
---

When brainstorming:
1. Ask user for problem statement
2. Generate 5-10 diverse ideas
3. Evaluate each on feasibility, impact, effort
4. Recommend top 3 with rationale
```

**systematic-debugging.md**
```markdown
---
name: systematic-debugging
description: Methodical debugging workflow
---

When debugging:
1. Reproduce the issue
2. Isolate the component
3. Form hypotheses
4. Test hypotheses systematically
5. Verify the fix
```

### Plugin Examples (Good Use Cases)

**GUS Plugin**
- Queries Salesforce work items
- Creates/updates bugs
- Links records
- **Why plugin**: Needs API access, authentication, complex queries

**Slack Plugin**
- Searches Slack history
- Reads threads
- Posts messages
- **Why plugin**: Needs Slack API, handles OAuth, real-time updates

**Custom Context Manager Plugin** (Future)
- Manages CLAUDE.md files
- Validates configuration
- Templates from workspace
- **Why plugin**: Fast file operations, validation, team use

---

## Practical Guidelines

### Start with Skill If:
- ✅ You're still figuring out the workflow
- ✅ Instructions are mostly "read this, then do that"
- ✅ Only you will use it
- ✅ Speed isn't critical
- ✅ It's mostly guiding Claude's reasoning

### Upgrade to Plugin If:
- ✅ You use it 10+ times and it's stable
- ✅ Needs external API access
- ✅ Needs fast/reliable execution
- ✅ Team will use it
- ✅ Complex logic that's hard to express in markdown
- ✅ Needs validation or error handling

### Examples from Your Work

| Functionality | Current/Recommended Type | Reasoning |
|--------------|-------------------------|-----------|
| `manage-context` | **Skill** (for now) | Still iterating on workflow. Upgrade to plugin when stable. |
| Platform evaluation framework | **Skill** | Decision tree, doesn't need code |
| Temporal incident triage | **Plugin** (future) | Needs API access to Argus, logs, GUS |
| Code analysis guides | **Skill** | Guides Claude's reasoning process |
| Salesforce tool integration | **Plugin** | Needs API access, authentication |

---

## Creating Each Type

### Creating a Skill

```bash
# In sm-ai-toolkit workspace
mkdir -p skills/my-skill
cat > skills/my-skill/SKILL.md << 'EOF'
---
name: my-skill
description: What it does
---

# Instructions

When user invokes this skill:
1. Do X
2. Do Y
3. Do Z
EOF

# Use it
/my-skill
```

### Creating a Plugin

```bash
# In sm-ai-toolkit workspace
mkdir -p plugins/my-plugin
cd plugins/my-plugin

# Create MCP server (Python example)
# See: https://modelcontextprotocol.io/quickstart

# Install as plugin in Claude Code
# Configure in ~/.claude/settings.json
```

---

## Summary

| Aspect | Skill | Plugin |
|--------|-------|--------|
| **Language** | Markdown | Python/Node.js |
| **Execution** | Claude interprets | Code executes |
| **Speed** | Slower | Faster |
| **Complexity** | Low | High |
| **Flexibility** | High (natural language) | Medium (code logic) |
| **External APIs** | No | Yes |
| **Team Sharing** | Easy (copy .md) | Medium (install plugin) |
| **Maintenance** | Easy (edit text) | Medium (code changes) |

**Rule of Thumb**: Start with skill, upgrade to plugin when you need speed, reliability, or external integrations.

---

**For `manage-context`**: Keep as skill for now. After 3-4 weeks of use, evaluate if plugin is worth building.
