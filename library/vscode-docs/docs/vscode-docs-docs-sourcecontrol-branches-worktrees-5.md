---
title: "Git branches and worktrees in VS Code: Symlink ignored folders when creating a worktree"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Git branches and worktrees in VS Code: Symlink ignored folders when creating a worktree."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-4.md
---

# Git branches and worktrees in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Git branches and worktrees in VS Code: Symlink ignored folders when creating a worktree.

## Symlink ignored folders when creating a worktree

To reuse a large ignored folder without copying it into every worktree, use the setting(git.worktreeSymlinkFolders) setting (Experimental). Configure .gitignore-style patterns for folders that Git ignores in the current checkout. When VS Code creates a new worktree, including for an agent session, it symlinks matching folders that contain no tracked files. For example, to share installed dependencies:

```json
"git.worktreeSymlinkFolders": [
    "node_modules/"
]
```

Unlike setting(git.worktreeIncludeFiles), which copies files into each worktree, a symlink shares the original folder. Changes made through the symlink, including installing or removing dependencies, affect the folder in the current checkout and any other worktrees linked to it. Copy the folder instead if each worktree needs its own contents. For agent worktrees, only symlink folders that the agent can safely access and change.

## Automatically detect worktrees

By default, VS Code lists the worktrees that you create from the Source Control Repositories view. To also automatically detect worktrees that already exist in your repository, enable the setting(git.detectWorktrees) setting. When this setting is enabled, VS Code scans the repository for worktrees and shows them in the Source Control Repositories view.

To avoid scanning a large number of worktrees, VS Code limits the number of detected worktrees. Use the setting(git.detectWorktreesLimit) setting to change this limit. The default value is 50.

## Next steps

* [Inspect branch and commit history](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).
* [Stage and commit changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).
* [Publish and synchronize branches with a remote](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).
