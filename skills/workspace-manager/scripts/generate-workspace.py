#!/usr/bin/env python3
"""
Generate VS Code workspace files and Claude settings for multi-repo workspaces.

Usage:
    python generate-workspace.py \
        --name "core-temporal" \
        --output-dir "/Users/sakshi.mehrotra/Documents/repos/temporal_pt" \
        --repos "repo1:/path/to/repo1" "repo2:/path/to/repo2" \
        --settings-location "/path/to/primary/repo"
"""

import argparse
import json
import os
from pathlib import Path
from typing import List, Dict, Optional


def generate_workspace_file(
    name: str,
    repos: List[Dict[str, str]],
    output_path: Path
) -> None:
    """Generate a VS Code .code-workspace file."""

    workspace = {
        "folders": [
            {
                "name": repo["name"],
                "path": repo["path"]
            }
            for repo in repos
        ],
        "settings": {
            "files.exclude": {
                "**/.git": True,
                "**/node_modules": True,
                "**/target": True,
                "**/__pycache__": True,
                "**/.DS_Store": True
            }
        }
    }

    workspace_file = output_path / f"{name}.code-workspace"
    with open(workspace_file, 'w') as f:
        json.dump(workspace, f, indent=2)

    print(f"✓ Created workspace file: {workspace_file}")


def generate_claude_settings(
    repos: List[Dict[str, str]],
    settings_path: Path,
    pre_approve_all: bool = True
) -> None:
    """Generate Claude .claude/settings.json file."""

    repo_paths = [repo["path"] for repo in repos]

    settings = {
        "permissions": {
            "additionalDirectories": repo_paths,
            "allow": ["Read"]
        }
    }

    if pre_approve_all:
        # Add Edit permissions for all repos
        settings["permissions"]["allow"].extend([
            f"Edit({path}/**)" for path in repo_paths
        ])
        # Add common git commands
        settings["permissions"]["allow"].append("Bash(git *)")

    # Ensure .claude directory exists
    claude_dir = settings_path / ".claude"
    claude_dir.mkdir(exist_ok=True)

    settings_file = claude_dir / "settings.json"

    # Merge with existing settings if present
    if settings_file.exists():
        with open(settings_file, 'r') as f:
            existing = json.load(f)

        # Merge additionalDirectories
        if "permissions" in existing and "additionalDirectories" in existing["permissions"]:
            existing_dirs = set(existing["permissions"]["additionalDirectories"])
            new_dirs = set(repo_paths)
            settings["permissions"]["additionalDirectories"] = list(existing_dirs | new_dirs)

        # Merge allow rules
        if "permissions" in existing and "allow" in existing["permissions"]:
            existing_allow = set(existing["permissions"]["allow"])
            new_allow = set(settings["permissions"]["allow"])
            settings["permissions"]["allow"] = list(existing_allow | new_allow)

        print(f"⚠ Merged with existing settings at {settings_file}")

    with open(settings_file, 'w') as f:
        json.dump(settings, f, indent=2)

    print(f"✓ Created Claude settings: {settings_file}")


def parse_repo_spec(repo_spec: str) -> Dict[str, str]:
    """Parse repo specification in format 'name:/path/to/repo'."""
    if ':' not in repo_spec:
        raise ValueError(f"Invalid repo spec: {repo_spec}. Expected format: 'name:/path/to/repo'")

    name, path = repo_spec.split(':', 1)

    if not os.path.exists(path):
        raise ValueError(f"Repo path does not exist: {path}")

    return {"name": name, "path": path}


def main():
    parser = argparse.ArgumentParser(
        description="Generate VS Code workspace and Claude settings for multi-repo workspaces"
    )
    parser.add_argument(
        "--name",
        required=True,
        help="Workspace name (e.g., 'core-temporal')"
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        help="Directory where workspace file will be created"
    )
    parser.add_argument(
        "--repos",
        nargs="+",
        required=True,
        help="Repos in format 'name:/path/to/repo' (space-separated)"
    )
    parser.add_argument(
        "--settings-location",
        required=True,
        help="Directory where .claude/settings.json will be created"
    )
    parser.add_argument(
        "--no-pre-approve",
        action="store_true",
        help="Don't pre-approve Read/Edit permissions"
    )

    args = parser.parse_args()

    # Parse repos
    try:
        repos = [parse_repo_spec(spec) for spec in args.repos]
    except ValueError as e:
        print(f"❌ Error: {e}")
        return 1

    # Validate paths
    output_dir = Path(args.output_dir)
    if not output_dir.exists():
        print(f"❌ Output directory does not exist: {output_dir}")
        return 1

    settings_location = Path(args.settings_location)
    if not settings_location.exists():
        print(f"❌ Settings location does not exist: {settings_location}")
        return 1

    # Generate files
    print(f"\n🚀 Generating workspace: {args.name}")
    print(f"   Repos: {len(repos)}")
    print()

    generate_workspace_file(args.name, repos, output_dir)
    generate_claude_settings(
        repos,
        settings_location,
        pre_approve_all=not args.no_pre_approve
    )

    print()
    print("✅ Workspace created successfully!")
    print()
    print("To use:")
    print(f"  cursor {output_dir / f'{args.name}.code-workspace'}")
    print(f"  # or")
    print(f"  cd {settings_location} && claude")

    return 0


if __name__ == "__main__":
    exit(main())
