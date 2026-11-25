---
title: "View source control history"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/history.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use View source control history."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history-2.md
---

# View source control history

> Source: https://code.visualstudio.com/docs/sourcecontrol/history.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use View source control history.

Source control history helps you understand how a codebase changed, which commits affected a file, and who last changed a line. VS Code provides the Source Control Graph for repository history, the Timeline view for file history, and Git blame information for individual lines.

* Inspect or compare commits in the Source Control Graph.
* Review a file's revisions in the Timeline view.
* Find who last changed a line with Git blame.

## View branch and commit history

The Source Control Graph in the Source Control view (kb(workbench.view.scm)) shows your commit history and branch relationships. When your branch has an upstream branch, the graph also identifies incoming and outgoing commits.

Screenshot showing the Source Control Graph with commits and branch relationships.

## Inspect a commit

1. In the Source Control Graph, select a commit to expand its list of changed files.

1. Select a changed file to open its diff.

To review the commit's changes together in a multi-file diff, right-click the commit and select Open Changes. Selecting a commit to inspect it doesn't check it out or change your working files.

Changed binary files, such as images, remain in the multi-file diff and show Binary file changed instead of a text diff. When both file versions are available, select Open Diff to open the file in the normal diff editor, such as an image diff or applicable custom editor.

## Compare a commit with a branch or tag

1. In the Source Control Graph, right-click the commit you want to compare.

1. Select Compare with....

1. In the reference picker, select a local branch, remote branch, or tag.

The comparison opens in a multi-file diff. The selected reference is on the left and the commit is on the right.

The commit's context menu also provides these shortcuts when the current branch has the corresponding references:

* Compare with Remote compares the commit with the current branch's upstream reference.
* Compare with Merge Base compares the commit with the base branch that VS Code identifies for the current branch.

These actions compare committed revisions and don't switch your checked-out branch.

## Apply or check out a commit

* To apply a commit's changes to your current branch, right-click the commit in the Source Control Graph and select Cherry Pick.
* To check out the exact revision, right-click the commit and select Checkout (Detached).

> [!CAUTION]
> Checkout (Detached) updates your working files and leaves HEAD detached from any branch. [Create a branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) before making commits you want to keep.

## Understand incoming and outgoing commits

The graph identifies commits that differ between your current branch and its upstream branch:

* Incoming commits are available on the remote and have not been pulled.
* Outgoing commits exist locally and have not been pushed.

Select an Incoming Changes or Outgoing Changes entry to inspect its files, or right-click an individual commit and select Open Changes. Use the graph toolbar to fetch, pull, push, or sync changes.
