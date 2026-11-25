---
title: "Working with repositories and remotes: Push commits"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Working with repositories and remotes: Push commits."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-4.md
---

# Working with repositories and remotes

> Source: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Working with repositories and remotes: Push commits.

## Push commits

Pushing uploads your local commits to the remote repository. To push commits:

1. [Commit your changes locally](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).

1. Select More Actions (...) > Push in the Source Control view.

    To choose a specific remote, run Git: Push to... from the Command Palette (kb(workbench.action.showCommands)).

    You can also push your local commits by using the Push icon in the Source Control Graph view toolbar.

1. If prompted, sign in to authenticate with the remote.

Your commits are uploaded to the remote branch. Other team members can now pull your changes.

If the push is rejected because the remote has commits you don't have locally, follow the steps for a [non-fast-forward push rejection](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md). Don't force push to bypass the rejection.

> [!NOTE]
> If your branch doesn't have an upstream configured, VS Code prompts you to publish the branch first.

## Pull commits

Pulling fetches remote commits and integrates them into your current branch. Before pulling, commit your changes or [stash unfinished work](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) so Git doesn't stop because your local changes would be overwritten.

To pull commits, select More Actions (...) > Pull in the Source Control view. To choose a specific remote and branch, run Git: Pull from... from the Command Palette. You can also use the Pull icon in the Source Control Graph toolbar.

Git fast-forwards or merges the incoming commits unless your Git configuration specifies rebase or another pull strategy. If Git asks you to choose how to reconcile divergent branches, use your team's merge or rebase workflow.

After a successful pull, your branch contains the incoming commits. If conflicts stop the operation, [resolve the conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) and [complete the merge or rebase](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md). Pull doesn't push your local commits.

## Pull with rebase

Use rebase when your team expects a linear history and your local commits haven't been shared:

* Run Git: Pull (Rebase) from the Command Palette.

Git fetches the remote commits, then replays your local commits on top of them. If conflicts stop the rebase, [resolve them and continue the operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

> [!CAUTION]
> Rebase rewrites commit history. Avoid rebasing commits others are already using unless you've agreed on how to update the shared branch.

Learn more about [Git rebase](by-subject/git/general/git-git-rebase.md).

## Sync changes

Sync first pulls changes from the upstream branch, then pushes your outgoing commits. Use sync only when you intend to do both. Use Push to upload without pulling, Pull to integrate without uploading, or Fetch to inspect incoming changes without changing your working files.

If conflicts stop the pull, sync doesn't proceed to the push. [Complete the operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md), then push when you're ready to share the result.

To sync changes:

* Select Sync Changes in the Source Control view.
* Select the sync icon in the Status Bar.

Screenshot showing the Sync Changes button in the Source Control view.

The Status Bar sync indicator shows outgoing (↑) and incoming (↓) commits relative to the upstream branch. For example, ↑2 ↓1 means two outgoing commits and one incoming commit. These counts reflect the last known remote state. Fetch to check for newer remote commits.

> [!TIP]
> Configure the setting(git.confirmSync) setting to control whether VS Code asks for confirmation before syncing.
