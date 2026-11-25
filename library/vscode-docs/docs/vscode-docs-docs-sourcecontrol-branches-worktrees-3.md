---
title: "Git branches and worktrees in VS Code: Understanding worktrees"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Git branches and worktrees in VS Code: Understanding worktrees."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-4.md
---

# Git branches and worktrees in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Git branches and worktrees in VS Code: Understanding worktrees.

## Understanding worktrees

A Git repository normally has one working directory, called the primary worktree. A linked worktree is another working directory for the same repository. Each worktree checks out a branch in its own folder, so you can work on multiple branches at the same time without switching the files in your primary worktree.

The following table shows how the Git concepts relate:

| Concept | What it represents |
|---------|--------------------|
| Repository | The shared Git history, branches, tags, and remotes. |
| Branch | A movable pointer to a commit in the repository history. |
| Worktree | A working directory with its own checked-out files, staging area, and uncommitted changes. |

Worktrees share the repository history, but they don't share working files or uncommitted changes. Git also prevents the same local branch from being checked out in more than one worktree at a time.

For example, your primary worktree might have main checked out while a linked worktree contains the feature/theme-toggle branch. To bring work back to main, merge the feature branch's commits or migrate its uncommitted changes.

Worktrees are especially useful to:

* Develop multiple features in separate folders.
* Run different versions of an application side by side.
* Compare implementations across branches.
* Keep changes from parallel [agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md) separate.

## Create a worktree

To create a new worktree in VS Code:

1. Open the Source Control Repositories view from the Source Control view.

Screenshot showing the Source Control Repositories view with multiple repositories listed.

1. Select your repository, open the More Actions (...) menu, and choose Worktrees > Create Worktree.

Screenshot showing the worktree context menu in the Source Control Repositories view.

1. Follow the prompts to choose a branch and location for the new worktree.

    VS Code creates a new folder for the worktree at the specified location and checks out the selected branch into that folder.

The new worktree appears as a separate entry in the Source Control Repositories view.

## Switch between worktrees

VS Code can display multiple repositories (including worktrees) simultaneously:

* Each worktree appears as a separate repository in the Source Control Repositories view
* You can open multiple VS Code windows, each pointing to a different worktree
* Use File > Open Recent to quickly switch between worktree directories

## Open a worktree

There are multiple ways to open a worktree:

* Directly open the folder associated with the worktree in VS Code. VS Code automatically detects that it's a worktree of an existing repository.

* Right-click the worktree in the Source Control Repositories view and select Open Worktree in New Window or Open Worktree in Current Window.
