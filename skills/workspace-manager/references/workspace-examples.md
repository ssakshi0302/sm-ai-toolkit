# Workspace Configuration Examples

Complete examples for common workspace patterns.

## Example 1: Core Temporal Workspace

**Repos included:**
- temporal-packaging
- temporal-helm-charts
- temporal-proxy-server
- All 8 fedx repos
- sm-temporal (from temporal_oss)

### VS Code Workspace File: `core-temporal.code-workspace`

```json
{
  "folders": [
    {
      "name": "📦 temporal-packaging",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-packaging"
    },
    {
      "name": "⎈ temporal-helm-charts",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-helm-charts"
    },
    {
      "name": "🔌 temporal-proxy-server",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-proxy-server"
    },
    {
      "name": "🚀 sm-temporal",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_oss/sm-temporal"
    },
    {
      "name": "FedX: fit-config-addon",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/fit-config-addon"
    },
    {
      "name": "FedX: temporalfrontend",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalfrontend-fedx"
    },
    {
      "name": "FedX: temporalhistory",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalhistory-fedx"
    },
    {
      "name": "FedX: temporalmatching",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalmatching-fedx"
    },
    {
      "name": "FedX: temporalresourcemanager",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalresourcemanager-fedx"
    },
    {
      "name": "FedX: temporalui",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalui-fedx"
    },
    {
      "name": "FedX: temporalworker",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalworker-fedx"
    },
    {
      "name": "FedX: warden-docs",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/warden-docs"
    }
  ],
  "settings": {
    "files.exclude": {
      "**/.git": true,
      "**/node_modules": true,
      "**/target": true,
      "**/__pycache__": true
    }
  }
}
```

### Claude Settings: `.claude/settings.json`

Place in `temporal-packaging/.claude/settings.json`:

```json
{
  "permissions": {
    "additionalDirectories": [
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-packaging",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-helm-charts",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-proxy-server",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_oss/sm-temporal",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/fit-config-addon",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalfrontend-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalhistory-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalmatching-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalresourcemanager-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalui-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalworker-fedx",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/warden-docs"
    ],
    "allow": [
      "Read",
      "Edit(/Users/sakshi.mehrotra/Documents/repos/temporal_pt/**)",
      "Edit(/Users/sakshi.mehrotra/Documents/repos/temporal_oss/sm-temporal/**)",
      "Bash(git *)"
    ]
  }
}
```

---

## Example 2: MOs/Day2 Operations Workspace

**Repos included:**
- temporal-managed-operations
- temporalresourcemanager-fedx

### VS Code Workspace File: `mos-day2.code-workspace`

```json
{
  "folders": [
    {
      "name": "📋 temporal-managed-operations",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-managed-operations"
    },
    {
      "name": "FedX: temporalresourcemanager",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalresourcemanager-fedx"
    }
  ],
  "settings": {}
}
```

### Claude Settings: `.claude/settings.json`

Place in `temporal-managed-operations/.claude/settings.json`:

```json
{
  "permissions": {
    "additionalDirectories": [
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-managed-operations",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalresourcemanager-fedx"
    ],
    "allow": [
      "Read",
      "Edit(/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-managed-operations/**)",
      "Edit(/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx/temporalresourcemanager-fedx/**)",
      "Bash(git *)"
    ]
  }
}
```

---

## Example 3: Sample Workers Workspace (with Core Access)

**Repos included:**
- temporal-sample-worker-go
- temporal-sample-worker-java
- temporal-sample-worker-python
- temporal-sample-worker-helm-charts
- All repos from Core Temporal workspace (for reference)

### VS Code Workspace File: `sample-workers.code-workspace`

```json
{
  "folders": [
    {
      "name": "🔧 temporal-sample-worker-go",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-go"
    },
    {
      "name": "☕ temporal-sample-worker-java",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-java"
    },
    {
      "name": "🐍 temporal-sample-worker-python",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-python"
    },
    {
      "name": "⎈ sample-worker-helm-charts",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-helm-charts"
    },
    {
      "name": "📦 temporal-packaging (ref)",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-packaging"
    },
    {
      "name": "FedX repos (ref)",
      "path": "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx"
    }
  ],
  "settings": {}
}
```

### Claude Settings: `.claude/settings.json`

Place in `temporal-sample-worker-java/.claude/settings.json`:

```json
{
  "permissions": {
    "additionalDirectories": [
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-go",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-java",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-python",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-helm-charts",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-packaging",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-helm-charts",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-proxy-server",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/fedx"
    ],
    "allow": [
      "Read",
      "Edit(/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-sample-worker-*/**)",
      "Bash(git *)"
    ]
  }
}
```

---

## Example 4: User Settings (Common Repos)

**Applies to ALL workspaces:**
- SM-Notes (personal notes)
- temporal-doctor (shared skills)

### User Settings: `~/.claude/settings.json`

```json
{
  "permissions": {
    "additionalDirectories": [
      "/Users/sakshi.mehrotra/Documents/SM-Notes",
      "/Users/sakshi.mehrotra/Documents/repos/temporal_pt/temporal-doctor"
    ],
    "allow": [
      "Read",
      "Edit(/Users/sakshi.mehrotra/Documents/SM-Notes/**)"
    ]
  }
}
```

This makes notes and temporal-doctor skills available in every Claude session!

---

## Example 5: Research/On-Call Workspace

**Minimal workspace for dynamic work:**
- No pre-configured repos
- Relies on codesearch, deep-research, and other tools
- Common repos (notes, temporal-doctor) available via user settings

### VS Code Workspace File: `research.code-workspace`

```json
{
  "folders": [
    {
      "name": "📚 Research Scratch",
      "path": "/Users/sakshi.mehrotra/Documents/repos/research"
    }
  ],
  "settings": {}
}
```

### Claude Settings: `.claude/settings.json`

Place in `/Users/sakshi.mehrotra/Documents/repos/research/.claude/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "Read",
      "Bash(git *)"
    ]
  }
}
```

Note: This workspace intentionally has minimal `additionalDirectories` - use codesearch/deep-research tools for on-demand repo access.

---

## Usage

1. Save workspace file (e.g., `core-temporal.code-workspace`) in `temporal_pt/`
2. Create corresponding `.claude/settings.json` in the primary repo
3. Open workspace: `cursor /path/to/workspace.code-workspace`
4. Or cd to any repo in workspace and run `claude`
