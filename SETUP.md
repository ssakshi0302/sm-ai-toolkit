# Setup Instructions

## ✅ Current Status

Repository renamed and configured:
- ✅ Directory: `/Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit`
- ✅ Git initialized (branch: `main`)
- ✅ User settings updated (`~/.claude/settings.json`)
- ✅ Available in all Claude workspaces

## 🚀 Next Steps

### 1. Connect to GitHub

Create a **private** repository on GitHub:

```bash
# On GitHub: Create new private repo named 'sm-ai-toolkit'
# Then:

cd /Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit
git remote add origin git@github.com:YOUR_USERNAME/sm-ai-toolkit.git
git push -u origin main
```

### 2. Verify Setup

Test that the repo is available:

```bash
# Start Claude from any directory
cd ~/Documents/repos/temporal_pt/temporal-packaging
claude

# sm-ai-toolkit should be accessible
# Try: "List files in sm-ai-toolkit"
```

### 3. Add Your First Skill

```bash
cd /Users/sakshi.mehrotra/Documents/repos/sm-ai-toolkit
mkdir -p skills/my-first-skill
cd skills/my-first-skill

# Create SKILL.md with frontmatter
cat > SKILL.md << 'EOF'
---
name: my-first-skill
description: A test skill to verify the setup works
---

# My First Skill

This is a test skill.

## Usage

Just testing that skills work!
EOF

# Commit
git add .
git commit -m "Add first test skill"
git push
```

### 4. Share a Skill (When Ready)

When a skill is mature:

**To temporal-doctor (team):**
```bash
cp -r skills/useful-skill ~/Documents/repos/temporal_pt/temporal-doctor/skills/
cd ~/Documents/repos/temporal_pt/temporal-doctor
git add skills/useful-skill
git commit -m "Add useful-skill from sm-ai-toolkit"
git push
```

**To ai-toolkit (Salesforce broader sharing):**
```bash
# 1. Create ai-toolkit repo in Salesforce GitHub
# 2. Clone it
# 3. Copy skill
cp -r skills/useful-skill ~/path/to/ai-toolkit/skills/
# 4. Commit and push
```

## 🗂️ Organization Tips

### skills/
One directory per skill, following Agent Skills spec.

### settings/
Templates for `.claude/settings.json` configurations you reuse.

### rules/
Templates for `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` files.

### templates/
Document templates, code scaffolds, etc.

### scripts/
Helper scripts for automation, code generation, etc.

## 🔒 Privacy

Keep this repo **private** on your personal GitHub:
- Contains your personal workflow and experiments
- Share specific skills by copying, not by sharing repo
- Maintain control over what's public vs private

## 📚 References

- [Agent Skills Specification](https://agentskills.io/specification)
- [Workspace Setup](../workspaces/README.md)
- [Workspace Manager Skill](~/.claude/skills/workspace-manager/SKILL.md)
