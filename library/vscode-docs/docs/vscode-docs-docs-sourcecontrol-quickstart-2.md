---
title: "Quickstart: use source control in VS Code: Step 3: Stage and commit"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Quickstart: use source control in VS Code: Step 3: Stage and commit."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md
---

# Quickstart: use source control in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Quickstart: use source control in VS Code: Step 3: Stage and commit.

## Step 3: Stage and commit

Staging selects the version of a file to include in the next commit. Committing records those staged changes in local Git history.

1. Hover over README.md in Changes and select + (Stage Changes).

    The file moves to Staged Changes. Select it there to review the content that will be committed.

1. Enter Add practice README in the commit message input box at the top of the Source Control view.

1. Select Commit.

    README.md is no longer listed as changed. Its contents are still in your folder and are now recorded in Git history.

1. Expand Source Control Graph in the Source Control view and find the Add practice README commit.

    Select the commit to inspect the file it contains. This confirms that your first commit succeeded.

> [!NOTE]
> To remove a file from staging without losing edits, select - (Unstage Changes) beside it in Staged Changes. This is different from Discard Changes, which removes edits. See [undo and discard options](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) before removing work.

You can stop here and continue using Git locally. To practice again, add a line to README.md, save it, review the M (modified) entry, then stage and commit the change.

## Step 4: Sync with the server

This step is optional and requires a GitHub account. Publishing creates a repository in your account and uploads your local commits.

1. Open the Command Palette (kb(workbench.action.showCommands)) and run Publish to GitHub.

1. Sign in when prompted and return to VS Code.

1. Enter an available repository name, such as git-practice, and choose a private repository for this exercise.

1. When publishing finishes, open the repository on GitHub. Verify that it contains README.md and your commit.

After publishing, future commits are still local until you push them. In the Source Control view, select More Actions (...) > Push to upload commits. Sync Changes does more: it pulls remote changes before pushing your commits.

If a push fails, don't repeatedly sync or force-push. Use [source control troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md) to identify the cause.

## Next steps

* [Stage selected changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) to make focused commits.
* [Create a branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) to work on a separate feature.
* [Fetch, pull, and push](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) when collaborating with others.
