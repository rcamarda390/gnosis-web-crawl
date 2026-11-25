---
title: "Source control in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Source control in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview-2.md
---

# Source control in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Source control in VS Code.

Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. Use this page to choose a starting point or find the guide for a specific task.

Git tracks versions of files in a repository. GitHub is a service that hosts Git repositories and adds collaboration tools such as pull requests. You don't need a hosting account to use Git locally.

| What do you want to do? | Start here |
|------------------------|------------|
| Learn Git in the editor and make a first commit | [Source control quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) |
| Work on an existing project | [Clone a repository](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) |
| Choose changes to save in Git history | [Stage and commit changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Share local commits with a team | [Push, pull, and sync](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) |
| Undo or recover work | [Choose an undo action](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Resolve an error or unexpected behavior | [Troubleshoot source control](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md) |

The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them.

## Prerequisites

To use Git features in VS Code, you need:

* [Install Git](https://git-scm.com/download) on your machine. VS Code uses this installation for Git operations.

* Configure the name and email recorded in your commits. These values identify the author, not your sign-in credentials:

    ```bash
    git config --global user.name "<your-name>"
    git config --global user.email "<your-email>"
    ```

Replace the placeholders with your name and email. The [quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) walks through this setup. For background on Git concepts, see the [Git documentation](https://git-scm.com/doc).

## Get started with a repository

Open a repository folder with File > Open Folder... to use its Git history in VS Code. If you don't have a local repository yet, choose one of these paths:

* Start locally: [Initialize a repository and make a first commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) in a practice folder.

* Work on an existing project: [Clone a repository](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) from a Git host.

* Browse without cloning: Use the [GitHub Repositories extension](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md) for a virtual workspace. This workflow has different capabilities from a local checkout.

To share an existing local repository, [publish it](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) or [add a remote](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).

## Source control interface

Open the Source Control view (kb(workbench.view.scm)) to review and commit changes.

Screenshot showing staged changes in the Source Control view and a side-by-side comparison in the diff editor.

| Interface | Use it to |
|-----------|-----------|
| Source Control view | Review changed files, choose changes to stage, and commit them. |
| Diff editor | Compare versions of a file and stage individual changes. |
| Source Control Graph | Inspect commits, branches, and incoming or outgoing work. |
| Timeline view in Explorer | Inspect Git commits and local saves for one file. |
| Status Bar | Check the active branch and access synchronization actions. |
