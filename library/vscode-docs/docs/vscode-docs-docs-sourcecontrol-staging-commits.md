---
title: "Staging and committing changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Staging and committing changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-2.md
---

# Staging and committing changes

> Source: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Staging and committing changes.

Use the Source Control view in VS Code to choose exactly which changes go into a commit. This guide covers reviewing files, staging individual changes, committing, and choosing an undo action.

New to Git? Follow the [first-commit quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) to set up a practice repository and configure your commit identity.

For a specific task, jump to partial staging, committing, or undo and discard options.

## Git workflow

Saving a file, staging it, committing it, and pushing it are separate operations:

| Action | Result |
|--------|--------|
| Save | Writes your edits to the working file on disk. |
| Stage | Copies selected changes into the staging area, also called the index. |
| Commit | Records the staged snapshot in local Git history. |
| Push | Uploads local commits to a remote repository. |

Staging captures the selected content at that moment. If you edit the file again, those later edits are not included in the staged snapshot until you stage them too.

## View changes

The Source Control view (kb(workbench.view.scm)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status:

* Changes: lists all modified, added, or deleted files that are not yet staged for commit
* Staged Changes: lists files that have been staged and are ready to be committed

Screenshot showing a modified file and a new file under Changes in the Source Control view.

Notice that changed files are listed with a "U" (untracked), "M" (modified), or "D" (deleted) icon next to them to indicate the type of change. This change indicator is also shown in the Explorer view and in the editor tab title for modified files.

The source control icon in the Activity Bar also shows a badge with the number of affected files to give you a quick overview of your uncommitted changes.

> [!TIP]
> You can view the list of changes in either a flat or tree structure. Toggle this with the More Actions (...) > View & Sort > View as Tree/List option in the Source Control view toolbar.

### Why a file appears in both lists

A file can have both staged and unstaged changes. For example:

1. Edit a tracked file and stage it.
1. Edit the same file again and save it without staging.

The file now appears in both lists. Select it in Staged Changes to see the first edit, which is ready to commit. Select it in Changes to see the later edit, which is not included in that commit.

Stage the file again to include both edits, or commit the staged version and leave the later edit for another commit. Unstaging preserves both edits in your working file.

## Staging changes

Staging changes prepares them for adding to your next commit. You can stage entire files or specific lines and code blocks for more granular control.

To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. You can also drag files from the Changes section and drop them into the Staged Changes section to stage them.

Screenshot showing the action to stage changes in the Source Control view.

When you're using the tree view, you can stage entire folders by staging the folder itself. To stage all modified files at once, hover over the Changes header and select the + (plus) icon.

There are more specialized staging actions available in the Command Palette (kb(workbench.action.showCommands)). Type "Git: Stage" to see options for staging files.
