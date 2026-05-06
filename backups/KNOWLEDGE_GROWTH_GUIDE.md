# Knowledge Growth Guide

## How Claude Learns About Your Work

This guide explains how to **grow Claude's knowledge** about Salesforce, Temporal, your team, and tribal knowledge so you **never have to repeat yourself**.

---

## The System

### Two-Tier Knowledge System

**Workspace Knowledge** (Auto-loaded everywhere)
**Location**: `sm-ai-toolkit/knowledge/`

Shared across ALL projects:
- `salesforce_tools.md` - Falcon, Argus, GUS, etc.
- `salesforce_processes.md` - How Salesforce operates
- `team_conventions.md` - Your team's standards
- `tribal_knowledge.md` - Gotchas, tips, historical context

**Project Memory** (Auto-loaded per project)
**Location**: `~/.claude/projects/<project>/memory/`

Specific to each project:
- `temporal_patterns.md` - Temporal-specific learnings (Temporal project only)
- `argus_query_language.md` - Query patterns (Temporal project only)
- `platform_evaluations.md` - Platform research (Incident triaging project only)

**Key Insight**: 
- **Workspace** = Shared, update once, benefit everywhere
- **Project** = Specific to that project only

---

## How to Add Knowledge

### Method 1: Tell Claude Directly (Easiest)

**For Salesforce/cross-project knowledge:**
```
"Document in workspace: Falcon uses Bazel for builds and addon-based deployment"
```

**For project-specific knowledge:**
```
"Document in memory: Temporal replication uses stream-based for global namespaces"
```

Claude will:
1. Identify workspace vs project knowledge
2. Save to the right location
3. Confirm it's been saved

### Method 2: Use the Skill
```
/manage-context add-knowledge salesforce-tools
```

Claude will prompt you for what to document and add it to the right file.

### Method 3: Edit Directly
Open `~/.claude/projects/.../memory/<file>.md` and add information yourself.

---

## What to Document

### Document Salesforce Tools When You:
- Mention a tool Claude doesn't know
- Explain how a tool works
- Share integration patterns
- Discuss tool limitations

**Examples**:
- "Falcon is our CI/CD platform, uses Bazel"
- "Argus query syntax uses aggregators like sum, avg"
- "GUS is our work tracking, links to Salesforce records"

### Document Processes When You:
- Explain approval workflows
- Describe deployment processes
- Share org structure
- Discuss paved paths

**Examples**:
- "Security review required for new data sources"
- "Deploy during maintenance window on Tuesdays"
- "Paved path documentation is at [link]"

### Document Temporal Patterns When You:
- Find a pattern in the code
- Learn best practices
- Discover performance tips
- Understand failure modes

**Examples**:
- "Replication uses stream-based for global namespaces"
- "Always check replication lag AND DLQ depth together"
- "Hot shards happen when single namespace gets high load"

### Document Team Conventions When You:
- Mention team standards
- Explain review practices
- Share communication norms
- Discuss deployment norms

**Examples**:
- "Always use feature flags for new features"
- "PR size should be under 400 lines"
- "Ask in #temporal-dev for questions"

### Document Tribal Knowledge When You:
- Share a gotcha or pitfall
- Explain why something was done
- Mention a past incident lesson
- Share debugging tips

**Examples**:
- "Aurora failovers cause brief unavailable errors - expected"
- "March 9 incident taught us to always monitor DLQ"
- "Use this Argus query to find hot shards: ..."

---

## Example Workflows

### Scenario 1: You Mention a Tool
```
You: I need to check Falcon pipeline status

Claude: (doesn't know Falcon details yet)
        Let me check the Falcon pipeline. What's the project or job name?

You: Document this in memory: Falcon is Salesforce's CI/CD platform.
     It uses Jenkins under the hood, has addon-based deploys, and integrates
     with Argus. Pipeline status visible at go/falcon.

Claude: ✅ Added to memory/salesforce_tools.md under "Falcon"
        Now checking pipeline status...
        
Next conversation:
You: Check Falcon status for temporal-server

Claude: (remembers Falcon!)
        Checking Falcon pipeline for temporal-server at go/falcon...
```

### Scenario 2: You Explain a Pattern
```
You: [Code Analyst] Explain how Temporal handles replication failures

Claude: (analyzes code, provides explanation)
        Replication failures go to DLQ after retry exhaustion...

You: This is important. Document in memory: When replication tasks fail
     repeatedly, they move to DLQ. Always check both replication_lag
     AND dlq_size metrics together.

Claude: ✅ Added to memory/temporal_patterns.md under "Replication Architecture"
```

### Scenario 3: You Share Team Convention
```
You: We always wrap new features in GrowthBook feature flags

Claude: Got it. Should I document this convention?

You: Yes, document it

Claude: ✅ Added to memory/team_conventions.md under "Feature Flags"
```

---

## Knowledge Categories Mapped to Files

| What You're Sharing | Location | File |
|---------------------|----------|------|
| Salesforce tools (Falcon, Argus, GUS) | **Workspace** | `salesforce_tools.md` |
| How Salesforce operates (approvals, deployment) | **Workspace** | `salesforce_processes.md` |
| Your team's specific standards | **Workspace** | `team_conventions.md` |
| Gotchas, tips, historical context | **Workspace** | `tribal_knowledge.md` |
| Temporal code patterns, best practices | **Project** | `temporal_patterns.md` |
| Argus query patterns | **Project** | `argus_query_language.md` |
| Replication technical details | **Project** | `replication_global_namespace.md` |

---

## Reviewing What's Stored

### See Current Knowledge
```
/manage-context review
```

Shows:
- What roles are configured
- What projects are set up
- What memory files exist
- Summary of each file

### Read a Memory File
```
You: Show me what's in salesforce_tools memory

Claude: (reads and summarizes salesforce_tools.md)
```

---

## Best Practices

### ✅ DO
- Document as you go (when you explain something)
- Be specific (include examples, commands, links)
- Update when things change
- Document "why" not just "what"
- Include your team's context, not just generic info

### ❌ DON'T
- Wait to document "later" (you'll forget)
- Document obvious things (e.g., "Git is version control")
- Duplicate information (check if it's already there)
- Document temporary state (e.g., "current sprint goals")

---

## Growing Knowledge Over Time

### Week 1
You explain things a lot. Claude asks questions. You document as you go.

### Week 2-4
You notice you're explaining less. Claude remembers tools, processes, patterns.

### Month 2+
Claude operates with deep context. You rarely need to explain Salesforce-specific things or team conventions.

### Quarter 2+
New team members can read your memory files to ramp up on tribal knowledge.

---

## Special Case: Code Analysis Sessions

When using **[Code Analyst]** role to understand Temporal code:

**Pattern**: Analyze → Document Learnings

```
You: [Code Analyst] Explain how Temporal's history service processes tasks

Claude: (deep code analysis with examples)
        
You: Document the key pattern: History service uses shards for parallelism,
     each shard has independent queue processing...

Claude: ✅ Added to memory/temporal_patterns.md
```

**Result**: Next time someone asks about history service architecture, Claude knows!

---

## Why This Matters

### Without Memory
Every chat, you explain:
- What Falcon is
- How Argus queries work
- What replication patterns exist
- Team conventions
- Past incident lessons

### With Memory
Claude already knows all of that. You focus on **new problems**, not re-explaining context.

---

## Quick Commands

```bash
# Add tribal knowledge
"Document in memory: [your knowledge]"

# Add via skill
/manage-context add-knowledge [topic]

# Review what's stored
/manage-context review

# Check specific memory
"Show me what's in [memory-file-name]"
```

---

## Your Knowledge Files Are Here

### Workspace Knowledge (Shared)
```
~/Documents/repos/sm-ai-toolkit/knowledge/
├── README.md
├── salesforce_tools.md         # Falcon, Argus, GUS, etc.
├── salesforce_processes.md     # How Salesforce works
├── team_conventions.md         # Your team's standards
└── tribal_knowledge.md         # Gotchas and tips
```

### Project Memory (Temporal Project)
```
~/.claude/projects/.../temporal-oss-sm-temporal/memory/
├── MEMORY.md                          # Index
├── user_profile_project.md            # Your profile
├── temporal_patterns.md               # Temporal best practices
├── argus_query_language.md            # Query patterns
└── replication_global_namespace.md    # Replication details
```

---

**Start Now**: Next time you mention a Salesforce tool or explain something, say:
> "Document this in memory: [your explanation]"

Claude will save it and never forget! 🧠
