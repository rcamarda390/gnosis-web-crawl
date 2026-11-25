---
title: "Resolve merge conflicts in VS Code: Complete the merge operation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Resolve merge conflicts in VS Code: Complete the merge operation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts-4.md
---

# Resolve merge conflicts in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resolve merge conflicts in VS Code: Complete the merge operation.

## Complete the merge operation

First, resolve and save every conflicting file, then stage the resolutions. Inspect the staged diff and run the relevant tests before continuing.

Use the finish action for the operation that stopped:

| Operation | How to finish |
|-----------|---------------|
| Merge, including a pull that merges | Enter a merge commit message in the Source Control view and select Commit. |
| Rebase, including Pull (Rebase) | Run git rebase --continue in the repository's integrated terminal. Git might stop at another conflicting commit. Resolve it and continue again until the rebase finishes. |
| Cherry-pick | Run git cherry-pick --continue in the repository's integrated terminal. Repeat if a sequence of commits encounters more conflicts. |
| Restore a stash | Review the restored files and commit them when ready. A stash conflict does not require a merge commit. |

The VS Code commit action also continues an in-progress rebase after you stage the resolutions. If you are unsure which operation is active, run git status in the repository's terminal for Git's current state and next action.

After a merge, rebase, or cherry-pick finishes, check that git status no longer reports that operation in progress. Review the resulting history in the [Source Control Graph](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).

## Cancel an operation

To abandon the operation rather than resolve its conflicts, open the Command Palette (kb(workbench.action.showCommands)) and choose the matching command:

* Git: Abort Merge for a merge.
* Git: Abort Rebase for a rebase.
* Git: Abort Cherry Pick for a cherry-pick.

> [!CAUTION]
> Aborting removes the conflict-resolution work for that operation. Copy any edits you want to keep first. Git attempts to restore the pre-operation state, but might not be able to reconstruct uncommitted changes that existed before the operation.

These abort commands do not undo a stash restore. For stashed changes, inspect the working files and stash list before using [undo or discard actions](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).

## Resolve conflicts with AI (experimental)

> [!NOTE]
> AI-assisted conflict resolution is an experimental feature and requires GitHub Copilot access. [Set up Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) before using it.

VS Code can [use AI](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) to help resolve merge conflicts automatically. This feature analyzes both versions of the conflicting changes and proposes a resolution:

1. Open a file with conflicts in the editor.

1. Select Resolve Conflicts with AI in the editor.

Screenshot showing the AI merge conflict resolution button in the editor.

1. Review the agent's analysis and proposed edits in the Chat view and editor.

1. Accept the resolution or adjust it manually, then test the result.

1. Stage the resolved files and complete the operation.

The AI considers the merge base (the common ancestor of both branches) and the changes from each branch to generate a resolution that attempts to preserve the intent of both changes.

## Configure VS Code as default merge tool

To resolve conflicts from a terminal workflow, configure Git to use the VS Code 3-way merge editor. First, make sure the [code command is available](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

Run these commands in a Bash-compatible terminal:

```bash
git config --global merge.tool vscode
git config --global mergetool.vscode.cmd 'code --wait --merge "$REMOTE" "$LOCAL" "$BASE" "$MERGED"'
```

After a Git operation reports conflicts, run git mergetool to launch the editor. Git does not launch it automatically when the conflict occurs.

To configure the diff tool in the same terminal, run:

```bash
git config --global diff.tool vscode
git config --global difftool.vscode.cmd 'code --wait --diff "$LOCAL" "$REMOTE"'
```

Run git difftool to compare changes with this tool.
