---
title: "Working with repositories and remotes: Clone repositories"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Working with repositories and remotes: Clone repositories."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-3.md
---

# Working with repositories and remotes

> Source: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Working with repositories and remotes: Clone repositories.

## Clone repositories

Cloning creates a local copy of a remote repository on your machine. The cloned repository includes all branches, commits, and history from the remote. By default, Git configures a remote named origin pointing to the URL you cloned from.

To clone a repository, run the Git: Clone command in the Command Palette (kb(workbench.action.showCommands)), or select the Clone Repository button in the Source Control view.

Enter the repository URL. To browse repositories on GitHub, select Clone from GitHub, sign in when prompted, and choose a repository from the list. Cloning a public repository by URL doesn't generally require signing in.

Screenshot showing the Clone Repository prompt in VS Code.

When cloning, VS Code asks you to select a local folder to store the repository. After cloning, you can choose to open the cloned repository in a new window.

Cloning doesn't grant write permission. To push changes, use a repository you can write to or [create a fork](https://docs.github.com/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo). Review the [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) prompt before trusting code from another source.

The [GitHub Pull Requests and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension enhances the GitHub integration with pull request and issue management. Learn more about [working with GitHub in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md).

## Publish to GitHub

If you have a local repository that isn't connected to a remote, you can publish it directly to GitHub from VS Code.

To publish a repository to GitHub:

1. Open the Command Palette (kb(workbench.action.showCommands)) and run Publish to GitHub.

1. Sign in to GitHub if prompted.

1. Enter an available repository name and choose whether to create a public or private repository.

1. If prompted, select which files to include in the initial commit.

VS Code creates a new repository on GitHub, adds it as a remote, and pushes your commits.

> [!NOTE]
> Publish to GitHub creates a new hosted repository. Publish Branch uploads a branch to an existing remote and sets its upstream. If the hosted repository already exists, add it as a remote instead of creating another repository.

## Push, pull, and sync

Choose an operation based on whether you want to inspect, integrate, or share commits:

| Goal | Operation | Effect |
|------|-----------|--------|
| Check what changed on the remote | Fetch | Updates remote-tracking branches without changing your current branch or working files. |
| Bring remote commits into your current branch | Pull | Fetches and integrates commits locally. Doesn't upload your commits. |
| Share commits you've made locally | Push | Updates the remote branch. Doesn't pull or integrate remote changes. |
| Integrate remote commits, then share local commits | Sync | Pulls first, then pushes. Can change both your local branch and the remote branch. |

If you have multiple repositories open, select the intended repository before running an action.
