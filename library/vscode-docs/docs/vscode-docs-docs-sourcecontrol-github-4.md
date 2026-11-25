---
title: "Work with GitHub in VS Code: GitHub Repositories extension"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/github.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with GitHub in VS Code: GitHub Repositories extension."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-5.md
---

# Work with GitHub in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/github.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with GitHub in VS Code: GitHub Repositories extension.

## GitHub Repositories extension

The [GitHub Repositories](https://marketplace.visualstudio.com/items?itemName=github.remotehub) extension opens a GitHub repository as a virtual repository, so you can access its files directly from GitHub without creating a local clone. You can browse, search, edit, and commit changes, for example to review source code or make a small change to a file.

VS Code calls this a virtual workspace. It uses a virtual file system rather than files in a local checkout. To run terminal commands, build, or debug the project, continue in a local clone or another development environment.

Screenshot showing a remote repository opened with the GitHub Repositories extension.

## Opening a repository

After you install the GitHub Repositories extension, open a repository with the GitHub Repositories: Open Repository... command from the Command Palette (kb(workbench.action.showCommands)) or by selecting the Remote indicator in the lower-left corner of the Status Bar.

Screenshot showing the Remote indicator in the Status Bar.

When you run the Open Repository command, you then choose whether to open a repository from GitHub, open a Pull Request from GitHub, or reopen a repository that you had previously connected to.

If you haven't logged into GitHub from VS Code before, you'll be prompted to authenticate with your GitHub account.

Screenshot showing the repository picker for the GitHub Repositories extension.

You can provide the repository URL directly or search GitHub for the repository you want by typing in the text box.

After you select a repository or pull request, VS Code reloads the window and shows the repository contents in the Explorer view. You can open and edit files with syntax highlighting and bracket matching.

When you commit a change with the GitHub Repositories extension, it is committed directly to the repository on GitHub. Unlike a local clone, there is no separate push step.

Another feature of the GitHub Repositories extension is that every time you open a repository or branch, you get the up-to-date sources available from GitHub. You don't need to remember to pull to refresh as you would with a local repository.

The GitHub Repositories extension supports viewing and even committing LFS-tracked files without needing to install [Git LFS](https://git-lfs.github.com) (Large File System) locally. Add the file types you want tracked with LFS to a [.gitattributes file](https://git-lfs.com), then commit your changes directly to GitHub using the Source Control view.

## Use Copilot in a virtual repository

Open the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) in the editor window to ask questions about the code, search across files, or make edits with the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Because this is a virtual workspace, Copilot accesses repository files through the GitHub Repositories extension rather than a local checkout. Its terminal, Git, and worktree tools aren't available. To run or test your changes, continue in a local clone or another development environment.

## Switching branches

Select the branch indicator in the Status Bar to switch branches. You don't need to stash uncommitted changes first because the extension remembers your changes and reapplies them when you return to the branch.

Screenshot showing the branch indicator in the Status Bar.

## Remote Explorer

You can quickly reopen remote repositories with the Remote Explorer available on the Activity bar. This view shows you the previously opened repositories and branches.

Screenshot showing remote GitHub repositories in Remote Explorer.
