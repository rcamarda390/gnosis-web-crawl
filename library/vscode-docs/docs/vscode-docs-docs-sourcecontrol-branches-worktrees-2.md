---
title: "Git branches and worktrees in VS Code: Merge and publish branches"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Git branches and worktrees in VS Code: Merge and publish branches."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-3.md
---

# Git branches and worktrees in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Git branches and worktrees in VS Code: Merge and publish branches.

## Merge and publish branches

When your feature is complete, merge it back into the main branch:

1. Switch to the target branch (usually main or develop).
1. Run Git: Merge... from the Command Palette.
1. Select the branch to merge.

To publish a branch to your remote repository, use the Publish Branch action.

VS Code shows the merge result in the Source Control view. If there are conflicts, VS Code highlights them and provides tools to resolve them. Learn more about [resolving merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

## Manage stashes

A Git stash temporarily stores selected uncommitted changes. Use a stash when you need to switch branches or handle another task without creating a commit for unfinished work.

You can invoke stash commands from the Command Palette or from the More Actions (...) menu in the Source Control view.

### Create a stash

To stash your current changes:

1. Open the Command Palette (kb(workbench.action.showCommands)).

1. Run one of the following commands:

    * Git: Stash to store tracked changes.
    * Git: Stash (Include Untracked) to also store new, untracked files.
    * Git: Stash Staged to store only the changes in the Staged Changes section. This command requires Git 2.35 or later.

1. Enter an optional message that describes the stashed work.

Git stores the selected changes and removes them from the working directory. Changes outside the chosen scope remain: for example, Git: Stash leaves untracked files in place, and Git: Stash Staged leaves unstaged changes.

### View and restore stashed changes

Run Git: View Stash from the Command Palette to inspect the files in a stash before restoring it.

To restore stashed changes, choose one of these commands from the Command Palette or the More Actions (...) menu:

* Git: Apply Stash... restores a selected stash and keeps it in the stash list.
* Git: Pop Stash... restores a selected stash and removes it from the stash list.
* Git: Apply Latest Stash or Git: Pop Latest Stash performs the corresponding action on the most recent stash.

If the stashed changes conflict with changes in your working directory, resolve the conflicts before continuing. Learn more about [resolving merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

### Delete stashes

Run Git: Drop Stash... to permanently delete a selected stash, or run Git: Drop All Stashes... to delete every stash in the repository.

> [!CAUTION]
> Dropping a stash is difficult to undo. Verify that you no longer need the changes before you delete it.

## Working with Git worktrees

Use [Git worktrees](by-subject/git/general/git-git-worktree.md) to work on another branch without changing the files or unfinished work in your current folder.
