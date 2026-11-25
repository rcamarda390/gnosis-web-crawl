---
title: "Working with repositories and remotes: Fetch commits"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Working with repositories and remotes: Fetch commits."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-5.md
---

# Working with repositories and remotes

> Source: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Working with repositories and remotes: Fetch commits.

## Fetch commits

Fetching downloads commits from the remote repository without merging them into your local branch. This lets you review incoming changes before integrating them.

To fetch commits, select More Actions (...) > Fetch in the Source Control view. For other fetch options, use the Command Palette:

* Run Git: Fetch From All Remotes to fetch from all configured remotes.
* Run Git: Fetch (Prune) to also remove local remote-tracking references for branches deleted on the remote. This doesn't delete local branches. To always prune when fetching, use the setting(git.pruneOnFetch) setting.

After fetching, review incoming commits in the Source Control Graph before integrating them with Pull.

To automatically fetch commits in the background, use the setting(git.autofetch) setting. It is off by default in the editor window and on by default in the Agents window. To configure the fetch interval, use the setting(git.autofetchPeriod) setting (default 180 seconds). Automatic fetch doesn't pull or push.

## Status Bar sync actions

The Status Bar provides quick access to common repository and remote operations without opening the Source Control view.

### Branch indicator

The lower-left corner contains the branch indicator and a separate sync or publish action:

* Current branch name: select to switch branches.
* Sync status: shows incoming (↓) and outgoing (↑) counts. Select the sync action to pull, then push.
* Publishing state: shows Publish Branch when the current branch has no upstream. Select it to publish the branch.

Screenshot showing the branch indicator and sync status in the Status Bar.

The sync icon (rotating arrows) runs both operations. For push-only or pull-only actions, use the Source Control view or Command Palette instead.

## Configure Source Control actions

These settings affect the Source Control view and notifications, not the Status Bar indicators:

* setting(git.showActionButton): control whether commit, publish, and sync action buttons appear in the Source Control view.
* setting(git.showCommitInput): show or hide the commit message input in the Source Control view.
* setting(git.showPushSuccessNotification): show a notification after a successful push.

## Review incoming and outgoing history

The Source Control Graph shows how your current branch differs from its upstream branch. Use it to inspect incoming commits before you pull and outgoing commits before you push.

Learn more about [viewing commits and branch history in the Source Control Graph](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).

## Working with repositories

The Repositories view enables you to manage multiple Git repositories in a single workspace. This is useful when working with projects that span multiple repositories. The Repositories view also shows [Git worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) associated with your repositories.

Screenshot showing multiple Git repositories in the Repositories view.

To show the Repositories view, run the Source Control: Focus on Repositories View command from the Command Palette (kb(workbench.action.showCommands)). Configure the setting(scm.alwaysShowRepositories) setting to always show the Repositories view in the Source Control view.

For each repository, you can see the active branch, sync status, and access actions like fetch, pull, push, and more.

Detected repositories appear in the Repositories view when you open a workspace that contains them. Before staging, committing, or synchronizing, check the repository name and branch to ensure the action applies to the intended checkout.

### Repository selection modes

If you prefer to focus on a single repository or worktree at a time, you can switch to single repository mode. In that mode, you only see the changes and graph for the selected repository. When operating in multi-repo mode, the Source Control view shows changes across all repositories. Use the setting(scm.repositories.selectionMode) setting to switch between multi-repo and single-repo modes.
