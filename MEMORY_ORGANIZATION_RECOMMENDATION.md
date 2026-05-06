# Memory Organization Recommendation

## Current Situation

Memory is stored in `~/.claude/projects/<project-hash>/memory/`, which is:
- ✅ Private to your machine (not in shared repo)
- ✅ Per-project (each project has its own memory directory)
- ❌ Scattered across multiple project directories
- ❌ Hard to maintain tribal knowledge that spans projects

Example:
```
~/.claude/projects/
├── -Users-sakshi-...-temporal-oss-sm-temporal/
│   └── memory/
│       ├── salesforce_tools.md
│       ├── temporal_patterns.md
│       └── ...
├── -Users-sakshi-...-incident-triaging-evaluation/
│   └── memory/
│       ├── salesforce_tools.md (duplicate!)
│       └── ...
└── -Users-sakshi-...-another-project/
    └── memory/
        └── salesforce_tools.md (duplicate again!)
```

**Problem**: Salesforce tribal knowledge (Falcon, Argus, team conventions) is duplicated across projects or missing from some.

---

## Recommendation: Centralized + Project-Specific Memory

### Structure

```
sm-ai-toolkit/                              # Workspace (available everywhere)
└── knowledge/                              # NEW: Centralized knowledge base
    ├── README.md
    ├── salesforce_tools.md                 # Shared: Falcon, Argus, GUS
    ├── salesforce_processes.md             # Shared: How Salesforce works
    ├── team_conventions.md                 # Shared: Team standards
    └── tribal_knowledge.md                 # Shared: General gotchas

~/.claude/projects/<temporal-project>/
└── memory/
    ├── MEMORY.md                           # Index
    ├── user_profile_project.md             # Your profile
    ├── argus_query_language.md             # Temporal-specific
    ├── replication_global_namespace.md     # Temporal-specific
    └── temporal_patterns.md                # Temporal-specific

~/.claude/projects/<incident-triaging-project>/
└── memory/
    ├── MEMORY.md
    └── platform_evaluations.md             # Incident triaging-specific
```

### How It Works

**Salesforce/General Knowledge** → `sm-ai-toolkit/knowledge/`
- Available in ALL projects (via workspace)
- Single source of truth
- Update once, benefit everywhere

**Project-Specific Knowledge** → `~/.claude/projects/<project>/memory/`
- Only loaded when in that project
- Temporal-specific patterns
- Project-specific context

---

## Implementation

### Step 1: Create Centralized Knowledge Base

```bash
cd /Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit
mkdir -p knowledge
```

### Step 2: Move Shared Knowledge

**Move from project memory to workspace:**
```bash
# Move Salesforce-related knowledge
mv ~/.claude/projects/-Users-sakshi-...-temporal-oss-sm-temporal/memory/salesforce_tools.md \
   sm-ai-toolkit/knowledge/

mv ~/.claude/projects/-Users-sakshi-...-temporal-oss-sm-temporal/memory/salesforce_processes.md \
   sm-ai-toolkit/knowledge/

mv ~/.claude/projects/-Users-sakshi-...-temporal-oss-sm-temporal/memory/team_conventions.md \
   sm-ai-toolkit/knowledge/

mv ~/.claude/projects/-Users-sakshi-...-temporal-oss-sm-temporal/memory/tribal_knowledge.md \
   sm-ai-toolkit/knowledge/
```

### Step 3: Update MEMORY.md Index

In each project's `~/.claude/projects/<project>/memory/MEMORY.md`:

```markdown
# Memory Index

## Shared Knowledge (from sm-ai-toolkit workspace)
- [Salesforce Tools](~/Documents/repos/sm-ai-toolkit/knowledge/salesforce_tools.md) - Falcon, Argus, GUS
- [Salesforce Processes](~/Documents/repos/sm-ai-toolkit/knowledge/salesforce_processes.md) - How things work
- [Team Conventions](~/Documents/repos/sm-ai-toolkit/knowledge/team_conventions.md) - Standards
- [Tribal Knowledge](~/Documents/repos/sm-ai-toolkit/knowledge/tribal_knowledge.md) - Gotchas, tips

## Project-Specific Knowledge
- [Argus Query Language](argus_query_language.md) - Query patterns for this project
- [Temporal Patterns](temporal_patterns.md) - Temporal-specific learnings
- [Replication Context](replication_global_namespace.md) - Replication details
```

### Step 4: Tell Claude About Workspace Knowledge

When you want Claude to reference workspace knowledge:
```
"Document this in workspace knowledge: Falcon uses Bazel..."
```

Claude will save to `sm-ai-toolkit/knowledge/` instead of project memory.

---

## Benefits

### ✅ Single Source of Truth
Salesforce knowledge in one place, not duplicated across projects.

### ✅ Available Everywhere
`sm-ai-toolkit` workspace is loaded in all projects, so knowledge is always accessible.

### ✅ Easy Maintenance
Update Salesforce tool info once, all projects see it.

### ✅ Clear Separation
- **Workspace knowledge**: Shared, cross-project
- **Project memory**: Project-specific context

### ✅ Safe for Shared Repos
Temporal repo stays clean - no personal/tribal knowledge committed.

---

## Knowledge Classification

### → sm-ai-toolkit/knowledge/ (Workspace)

**What belongs here:**
- ✅ Salesforce tools (Falcon, Argus, GUS, GrowthBook)
- ✅ Salesforce processes (deployments, approvals, paved paths)
- ✅ Team conventions (all teams you work with)
- ✅ General tribal knowledge (gotchas that apply across projects)
- ✅ Your working style (preferences, patterns)

**Why workspace:**
- Used across multiple projects
- Changes rarely or applies everywhere when it does
- Safe to version control (in private sm-ai-toolkit repo)

### → ~/.claude/projects/<project>/memory/ (Project-Specific)

**What belongs here:**
- ✅ Project-specific patterns (Temporal replication patterns)
- ✅ Project-specific query syntax (Argus for this project's metrics)
- ✅ Project architecture (how THIS project is structured)
- ✅ Project history (incidents, decisions specific to this project)

**Why project memory:**
- Only relevant when working in this project
- Different projects might have different approaches
- Managed by Claude Code's memory system

---

## Updated Workflow

### Adding Knowledge

**Salesforce/General Knowledge:**
```
You: Document in workspace: Falcon pipeline status at go/falcon

Claude: ✅ Added to sm-ai-toolkit/knowledge/salesforce_tools.md
        Available in all projects now.
```

**Project-Specific Knowledge:**
```
You: Document in memory: Temporal replication uses stream-based for global namespaces

Claude: ✅ Added to project memory/temporal_patterns.md
        Only loaded when in Temporal project.
```

### Using Knowledge

Claude automatically:
1. Loads workspace knowledge from `sm-ai-toolkit/knowledge/`
2. Loads project-specific memory from `~/.claude/projects/<project>/memory/`

You never have to specify - it just works!

---

## Migration Plan

### Phase 1: Create Structure ✅
```bash
mkdir -p sm-ai-toolkit/knowledge
```

### Phase 2: Move Shared Knowledge ✅
Move salesforce_tools, salesforce_processes, team_conventions, tribal_knowledge to workspace.

### Phase 3: Update Memory Indexes
Update each project's MEMORY.md to reference workspace knowledge.

### Phase 4: Update manage-context Skill
Update skill to prompt: "Workspace or project memory?"

### Phase 5: Test
Start new chat in any project, verify both workspace and project knowledge load.

---

## Comparison: Before vs After

### Before (Current)
```
Project A memory/ → salesforce_tools.md (copy 1)
Project B memory/ → salesforce_tools.md (copy 2)
Project C memory/ → salesforce_tools.md (copy 3)
```
❌ Duplicated  
❌ Out of sync  
❌ Hard to maintain

### After (Recommended)
```
sm-ai-toolkit/knowledge/ → salesforce_tools.md (single copy)
Project A memory/ → temporal_patterns.md (unique to A)
Project B memory/ → platform_evaluations.md (unique to B)
Project C memory/ → api_patterns.md (unique to C)
```
✅ Single source  
✅ Always in sync  
✅ Easy to maintain

---

## Answer to Your Question

> Should I create one repo for Salesforce tribal knowledge or add it as a directory in my ai-toolkit?

**Recommendation: Add as directory in sm-ai-toolkit**

**Why:**
- ✅ Already have sm-ai-toolkit as workspace (available everywhere)
- ✅ Keeps everything in one place
- ✅ Easy to maintain
- ✅ No need for another repo
- ✅ Can version control alongside your skills and templates

**Structure:**
```
sm-ai-toolkit/
├── skills/                    # Custom skills
├── rules/                     # CLAUDE.md system templates
├── knowledge/                 # NEW: Salesforce tribal knowledge
│   ├── README.md
│   ├── salesforce_tools.md
│   ├── salesforce_processes.md
│   ├── team_conventions.md
│   └── tribal_knowledge.md
├── settings/                  # Settings templates
└── templates/                 # Document templates
```

**Alternative (if you want separate repo):**
Create `salesforce-knowledge` repo, but you'd need to configure it as another workspace. More overhead, less necessary.

---

## Next Step

Run this to set up the structure:

```bash
cd /Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit
mkdir -p knowledge
```

Then I'll help you migrate the knowledge files and update the system!
