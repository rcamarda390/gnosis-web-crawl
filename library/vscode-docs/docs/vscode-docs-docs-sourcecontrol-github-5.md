---
title: "Work with GitHub in VS Code: Create pull requests"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/github.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with GitHub in VS Code: Create pull requests."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-4.md
---

# Work with GitHub in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/github.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with GitHub in VS Code: Create pull requests.

## Create pull requests

If your workflow uses Pull Requests, rather than direct commits to a repository, you can create a new PR from the Source Control view. You'll be prompted to provide a title and create a new branch.

Screenshot showing the Create Pull Request button in the Source Control view.

Once you have created a Pull Request, you can use the [GitHub Pull Request and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension to review, edit, and merge your PR as described [earlier](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md) in this topic.

## Virtual file system

Some extensions and operations require a local file system and are unavailable or have limited functionality in a virtual workspace. To check feature support, hover over the Remote indicator in the Status Bar and select the features are not available link.

Screenshot showing unavailable virtual workspace features in the Remote indicator hover.

Extension authors can learn more about running in a virtual file system and workspace in the [Virtual Workspaces extension author's guide](https://github.com/microsoft/vscode/wiki/Virtual-Workspaces).

## Continue working on

Sometimes you'll want to switch to working on a repository in a development environment with support for a local file system and full language and development tooling. The GitHub Repositories extension makes it easy for you to:

* Create a GitHub codespace (if you have the [GitHub Codespaces extension](https://marketplace.visualstudio.com/items?itemName=GitHub.codespaces)).
* Clone the repository locally.
* Clone the repository into a Docker container (if you have [Docker](https://docker.com/) and the Microsoft [Container Tools extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) installed).

To switch development environments, use the Continue Working On command from the Command Palette (kb(workbench.action.showCommands)) or select the Remote indicator in the Status Bar.

Screenshot showing development environment options for the Continue Working On command.

If you are using the [browser-based editor](by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces.md), the Continue Working On command has the options to open the repository locally or within a cloud-hosted environment in [GitHub Codespaces](https://github.com/features/codespaces).

Screenshot showing Continue Working On options in the browser-based editor.

The first time that you use Continue Working On with uncommitted changes, you will have the option to bring your edits to your selected development environment using Cloud Changes, which stores your pending changes on the same VS Code service used for Settings Sync.

These changes are deleted from our service once they are applied to your target development environment. If you choose to continue without your uncommitted changes, you can always change this preference later by configuring the setting "workbench.cloudChanges.continueOn": "prompt".

## Continue working on (cont. 1)

In the event that your pending changes are not automatically applied to your target development environment, you can view, manage, and delete your stored changes using the Cloud Changes: Show Cloud Changes command.

## Next steps

* [Resolve merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) when branches contain competing changes.
* [Troubleshoot authentication and push failures](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md) when remote operations fail.
* [Manage branches and worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) for parallel pull request work.
