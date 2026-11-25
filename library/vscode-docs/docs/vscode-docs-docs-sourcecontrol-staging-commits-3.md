---
title: "Staging and committing changes: Undo the last commit"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Staging and committing changes: Undo the last commit."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-4.md
---

# Staging and committing changes

> Source: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Staging and committing changes: Undo the last commit.

## Undo the last commit

For a commit you haven't pushed, select More Actions (...) > Commit > Undo Last Commit in the Source Control view.

The commit is removed from local branch history and its changes remain staged so you can edit or commit them again. If you undo the repository's first commit, its files become untracked instead.

Don't use this action to undo shared history. Revert a pushed commit instead.

## Undo a pushed commit

Reverting creates a new commit that reverses an earlier commit. It preserves the shared history and does not require a force push.

For a regular, non-merge commit:

1. Open the branch containing the commit. Commit or [stash](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) any pending changes before continuing.

1. Find the commit's hash in the [Source Control Graph](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md), or run git log --oneline in the integrated terminal.

1. Run the following command in the repository's terminal, replacing <commit-hash> with that hash:

    ```bash
    git revert --no-edit <commit-hash>
    ```

    If successful, Git creates a new commit with a generated revert message. If there are conflicts, resolve and stage the files, then run git revert --continue. To cancel an in-progress revert, run git revert --abort.

1. Review the new commit in the graph, test the result, and [push the commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).

Reverting a merge commit requires choosing which parent to keep. Consult your team and the [Git revert documentation](by-subject/git/general/git-git-revert.md) before reverting a merge.

## Discard changes

> [!CAUTION]
> Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit.

Right-click a file in Changes and select Discard Changes. Review the confirmation before continuing.

* For a tracked file, discard restores the staged version. If there are no staged edits, this is the version in the current commit. Staged changes are preserved.
* For an untracked file, discard removes the file.

Discarded edits to tracked files are not moved to the Recycle Bin or Trash. Untracked files can be moved there when setting(git.discardUntrackedChangesToTrash) is on and the environment supports it. Remote environments and other limitations can result in permanent deletion.

If you already discarded work, check the [Timeline view](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md) for local history entries and, for deleted untracked files, the Recycle Bin or Trash. Neither is a guaranteed backup.

## Review changes with the diff editor

The diff editor shows what changed in your files by comparing the original and modified versions. It can show changes in a side-by-side or inline layout.

Select a file in the Source Control view to open its diff. For a tracked file, the comparison depends on the list:

| List | Comparison | Question it answers |
|------|------------|---------------------|
| Changes | Staged version (index) against the working file | What edits have I not staged yet? |
| Staged Changes | Current commit (HEAD) against the staged version | What will my next commit contain? |

If a file has no staged edits, its staged version matches the current commit. A new, untracked file has no earlier tracked version. See why a file can appear in both lists.

> [!TIP]
> For large files, collapse the unchanged sections by selecting the Collapse Unchanged Regions button in the diff editor toolbar. This helps you focus on the actual changes. You can also quickly navigate between changes using the Next Change and Previous Change buttons.
