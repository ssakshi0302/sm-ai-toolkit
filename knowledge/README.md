# Workspace Knowledge Base

**Purpose**: Centralized knowledge that applies across ALL projects. Auto-loaded in every Claude session via sm-ai-toolkit workspace.

## 📁 Structure

```
knowledge/
├── README.md                    # This file
├── salesforce_tools.md          # Falcon, Argus, GUS, GrowthBook, etc.
├── salesforce_processes.md      # How Salesforce operates (deployments, approvals)
├── team_conventions.md          # Your team's standards and practices
└── tribal_knowledge.md          # Gotchas, tips, historical context
```

## 🎯 What Belongs Here

### ✅ DO store here:
- **Salesforce tools** - How Falcon, Argus, GUS, etc. work
- **Salesforce processes** - Deployment workflows, approval processes, paved paths
- **Team conventions** - Standards that apply across all your work
- **Tribal knowledge** - Gotchas and tips that aren't project-specific
- **Your working patterns** - How you prefer to work

### ❌ DON'T store here:
- Project-specific patterns (goes in project memory)
- Temporary state (current sprint goals, etc.)
- Sensitive information (credentials, private data)
- Project-specific architectures

## 🔄 Workspace vs Project Memory

**Workspace Knowledge** (`sm-ai-toolkit/knowledge/`)
- Shared across ALL projects
- Single source of truth
- Version controlled in your private repo
- Examples: "Falcon uses Bazel", "Team uses GrowthBook for feature flags"

**Project Memory** (`~/.claude/projects/<project>/memory/`)
- Specific to ONE project
- Managed by Claude Code
- Not version controlled
- Examples: "Temporal replication patterns", "This project's Argus queries"

## 📝 Adding Knowledge

### Method 1: Tell Claude (Easiest)
```
You: Document in workspace: Falcon is our CI/CD platform, uses Bazel for builds

Claude: ✅ Added to sm-ai-toolkit/knowledge/salesforce_tools.md
```

### Method 2: Use the Skill
```
/manage-context add-knowledge salesforce-tools
```

### Method 3: Edit Directly
Open the file and add information yourself.

## 🚀 How It Works

1. **sm-ai-toolkit is configured as workspace** in `~/.claude/settings.json`
2. **Claude loads workspace** in every session, regardless of project directory
3. **Knowledge files are automatically read** when relevant to the task
4. **You never repeat yourself** - Claude remembers Salesforce context

## 📊 Benefits

✅ **Single source of truth** - Update once, everywhere benefits  
✅ **No duplication** - Not copied across projects  
✅ **Always available** - Loaded in all sessions  
✅ **Version controlled** - Track changes in git  
✅ **Easy to maintain** - Edit markdown files  

---

**Start adding knowledge**: Next time you explain a Salesforce tool or team convention, say "Document in workspace: [your knowledge]"
