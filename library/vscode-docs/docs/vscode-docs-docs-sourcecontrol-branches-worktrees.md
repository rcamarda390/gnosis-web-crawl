---
title: "Git branches and worktrees in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Git branches and worktrees in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees-2.md
---

# Git branches and worktrees in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Git branches and worktrees in VS Code.

Create and switch branches, set aside unfinished changes, and work on multiple branches in separate folders with the Git tools in VS Code.

Choose the workflow for your task:

* Use branches to keep separate lines of development and switch between them in one folder.
* Use a stash to set aside uncommitted changes without creating a commit.
* Use worktrees to keep multiple branches checked out in separate folders at the same time.

## Working with branches

Branches are lightweight, movable pointers to specific commits in your Git history. Create a branch to develop a feature independently, then merge it into a target branch when the work is ready.

## View current branch

The current branch appears in several places in VS Code:

* Status Bar: shows the current branch name and provides quick branch switching
* Repositories view: displays the current branch in the repository header
* Source Control Graph: visually represents branch relationships and history

Screenshot showing the current branch displayed in the Status Bar and Source Control view.

## Switch between branches

Switching to a different branch is called "checking out" a branch in Git terminology. When you check out a branch, Git updates your working directory to match that branch's state.

To switch to a different branch:

1. Select the branch name in the Status Bar, or run the Git: Checkout to command from the Command Palette (kb(workbench.action.showCommands)).

2. Choose from the list of available branches:
   * Local branches: Branches that exist on your local machine
   * Remote branches: Branches from the remote repository that you can check out locally
   * Recent branches: Recently used branches

> [!TIP]
> If you have uncommitted changes when switching branches, Git might prevent the switch to avoid losing work. Consider committing your changes or using a stash before switching.

## Create new branches

To create a branch from your current commit (HEAD):

1. Run Git: Create Branch... from the Command Palette (kb(workbench.action.showCommands)).

1. Enter a name for your new branch. Use descriptive names like feature/user-authentication or bugfix/login-error.

To start from a different branch or tag:

1. Run Git: Create Branch From... from the Command Palette.

1. Select the source branch or tag, such as main or origin/main.

1. Enter the new branch name.

Both commands switch to the new branch after creation. You can also select the branch name in the Status Bar and choose Create new branch... or Create new branch from....

Screenshot showing the branch picker with Create new branch and Create new branch from actions.

VS Code can generate random branch names. Configure this with the setting(git.branchRandomName.enable) and setting(git.branchRandomName.dictionary) settings.

> [!TIP]
> If you use the [GitHub Pull Requests and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension, you can create branches directly from GitHub issues, which gets you started working in a new local branch and automatically prefills the pull request for you.

## Rename and delete branches

To rename the current branch:

1. Run Git: Rename Branch from the Command Palette or select it from the More Actions (...) menu.
1. Enter the new branch name.

To delete a branch:

1. Switch to a different branch (you can't delete the currently active branch).
1. Run Git: Delete Branch from the Command Palette or select it from the More Actions (...) menu.
1. Select the branch to delete from the list.

You can also delete a remote branch by using the matching Delete Remote Branch action.

> [!CAUTION]
> Deleting a branch permanently removes it from your local repository. Make sure the branch has been merged or you no longer need the changes.
