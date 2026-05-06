# CLAUDE.md System Rules & Templates

**Purpose**: Reusable templates and organizational patterns for the CLAUDE.md role-aware context system.

## 📁 Structure

```
claude-md-system/
├── README.md                    # This file
├── roles/                       # Role templates
│   ├── staff-engineer.md
│   ├── code-analyst.md
│   ├── on-call.md
│   └── tech-lead.md
├── context-templates/           # Domain context templates
│   ├── monitoring.md
│   ├── incidents.md
│   ├── security.md
│   └── performance.md
├── memory-templates/            # Memory file templates
│   ├── salesforce_tools.md
│   ├── temporal_patterns.md
│   └── team_conventions.md
└── project-templates/           # Project setup templates
    ├── code-project/
    └── research-project/
```

## 🚀 Usage

### Starting a New Project

**Option 1: Use manage-context skill**
```
/manage-context add-project
```

**Option 2: Copy templates manually**
```bash
# For a code project
cp -r sm-ai-toolkit/rules/claude-md-system/project-templates/code-project/* ~/Documents/repos/your-project/

# For a research project
cp -r sm-ai-toolkit/rules/claude-md-system/project-templates/research-project/* ~/Documents/repos/your-project/
```

### Adding a New Role

**Option 1: Use manage-context skill**
```
/manage-context add-role
```

**Option 2: Copy template manually**
```bash
# View available role templates
ls sm-ai-toolkit/rules/claude-md-system/roles/

# Edit your global CLAUDE.md and add the role
```

### Adding Domain Context

```bash
# Copy a template
cp sm-ai-toolkit/rules/claude-md-system/context-templates/security.md \
   your-project/.claude/context/

# Customize for your project
```

## 📋 Role Templates Available

- **staff-engineer.md** - Architecture, design, strategy, building/implementing
- **code-analyst.md** - Understanding existing code, finding patterns
- **on-call.md** - Incident response, fast triage
- **staff-review.md** - Peer reviews (code, docs, designs) as Staff Engineer

## 📦 Context Templates Available

- **monitoring.md** - Observability, metrics, dashboards, alerts
- **incidents.md** - On-call response, incident management
- **security.md** - Security reviews, compliance, threat modeling
- **performance.md** - Performance optimization, profiling, tuning
- **api-design.md** - API design patterns and standards
- **database.md** - Database patterns, migrations, optimization

## 🧠 Memory Templates Available

- **salesforce_tools.md** - Salesforce-specific tools and platforms
- **salesforce_processes.md** - How Salesforce operates
- **temporal_patterns.md** - Temporal-specific learnings
- **team_conventions.md** - Team standards and practices
- **tribal_knowledge.md** - Gotchas, tips, historical context

---

**Maintenance**: When you discover a new useful pattern in one project, consider adding it as a template here for reuse in other projects.
