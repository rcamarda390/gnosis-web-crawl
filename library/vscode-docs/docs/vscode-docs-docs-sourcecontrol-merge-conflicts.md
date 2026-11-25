---
title: "Resolve merge conflicts in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Resolve merge conflicts in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts-2.md
---

# Resolve merge conflicts in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resolve merge conflicts in VS Code.

When Git stops because it cannot combine changes automatically, use VS Code to resolve the conflicting files, review the result, and finish the operation.

Use inline actions for a small conflict or the 3-way merge editor to compare both sides. If you already resolved the files, go to complete the operation. To stop instead, see cancel an operation.

## Understanding merge conflicts

A merge conflict happens when Git encounters competing changes that it cannot automatically resolve. Common scenarios include:

* Two branches modify the same lines in a file
* One branch deletes a file that another branch modifies
* Two branches add different content at the same location

Conflicts can occur during a merge, pull, rebase, cherry-pick, or stash restore. The file resolution tools are similar, but the meaning of each side and the steps to finish depend on the operation.

> [!TIP]
> Learn more about [creating and managing branches](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) to organize your development work and minimize merge conflicts.

## Recognize conflicts in VS Code

When merge conflicts occur, VS Code provides multiple visual indicators to help you identify and resolve them. Files with conflicts appear in the Source Control view under a Merge Changes section.

## Editor conflict markers

When you open a file with conflicts, VS Code highlights the conflicting sections with the following markers:

* <<<<<<< HEAD (or another label): marks the start of the current side.
* =======: separates the two conflicting versions.
* >>>>>>> branch-name (or a commit identifier): marks the end of the incoming side.

Screenshot showing inline conflict markers and the current and incoming changes.

## Understand current and incoming changes

Read the labels and compare the content before accepting either side. 'Current' does not always mean your original feature branch.

| Operation | Current | Incoming |
|-----------|---------|----------|
| Merge, including a pull that merges | The checked-out target branch. | The branch being merged into it. |
| Rebase, including Pull (Rebase) | The new base plus commits already replayed. | The commit from your branch that Git is currently replaying. |
| Cherry-pick | The checked-out branch. | The commit being applied. |
| Restore a stash | The working state you are restoring into. | The stashed changes. |

> [!IMPORTANT]
> During a rebase, Git's 'ours' and 'theirs' roles are reversed from what you might expect: 'ours' is the new base and 'theirs' is your replayed work. Inspect the changes rather than choosing a side by name.

## CodeLens actions

Above each conflict, VS Code displays CodeLens actions that let you quickly resolve the conflict:

* Accept Current Change: keep only the current side of this conflict.
* Accept Incoming Change: keep only the incoming side.
* Accept Both Changes: keep both versions, one after the other.
* Compare Changes: open a diff view to compare the versions.

Accepting both does not guarantee valid code. You might still need to remove duplicates or combine the logic manually.
