---
title: "Git branches and worktrees in VS Code: Compare and migrate changes from a worktree"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Git branches and worktrees in VS Code: Compare and migrate changes from a worktree."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-5.md
---

# Git branches and worktrees in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Git branches and worktrees in VS Code: Compare and migrate changes from a worktree.

## Compare and migrate changes from a worktree

Use Compare with Workspace to review a changed worktree file against the primary worktree. Use Git: Migrate Worktree Changes... to move uncommitted changes, including untracked files, into the primary worktree. Migration doesn't merge commits. To bring in committed changes, merge the worktree's branch instead.

1. In a window with the primary repository open, make sure both it and the worktree appear in the Source Control Repositories view. If needed, turn on worktree detection.

1. Select the worktree, then right-click a changed file in the Source Control view and select Compare with Workspace.

Screenshot showing the compare with workspace option in the worktree context menu and side-by-side diff view.

1. Run Git: Migrate Worktree Changes... from the Command Palette. If prompted, select the primary repository as the destination and the worktree to migrate from.

1. Review the confirmation and select Proceed. After a successful migration, the changes are in the primary worktree and are removed from the source worktree.

If migration reports overlapping local changes, commit or stash those changes in the destination before retrying. If there are merge conflicts, resolve them before committing.

## Remove a worktree

For agent-managed worktrees, use [Worktree Cleanup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) to reclaim disk space while preserving session history and saving nonignored changes to the retained branches. The Git: Delete Worktree procedure below doesn't save uncommitted changes for you.

Remove a linked worktree when you no longer need its working directory:

1. Review the worktree's changes in the Source Control view. Commit, stash, or copy out any changes and local files you want to keep.

1. Open the primary repository's folder in VS Code, rather than the worktree you want to remove.

1. Run Git: Delete Worktree... from the Command Palette. Select the repository if prompted, then select the worktree to delete. Check the displayed folder path before selecting it.

Deleting a worktree removes its working directory, not its branch. Commits on that branch remain in the shared repository history. Deleting the branch is a separate action.

> [!CAUTION]
> Removing a worktree also removes ignored files in its folder, even when Git reports no changes. If the worktree contains modified or untracked files, VS Code offers Force Delete. Cancel and preserve those files unless you intend to discard them. Force Delete removes the worktree and its uncommitted changes.

## Include files when creating a worktree

When you create a worktree, Git doesn't copy files that are excluded by .gitignore, such as local configuration files, environment files, or installed dependencies. This behavior also applies when VS Code creates a worktree for an agent session.

Use the setting(git.worktreeIncludeFiles) setting (Experimental) to configure [glob patterns](https://aka.ms/vscode-glob-patterns) for files and folders to copy into a new worktree. A file is copied only when it matches one of the patterns and is also listed in .gitignore.

A common use is to copy the node_modules folder into each new worktree. This way, you can start working right away without having to reinstall dependencies. For example, configure the setting as follows to also copy a local .env file:

```json
"git.worktreeIncludeFiles": [
    ".env",
    "node_modules/**"
]
```

For agent worktrees, only include files that the agent can safely access.
