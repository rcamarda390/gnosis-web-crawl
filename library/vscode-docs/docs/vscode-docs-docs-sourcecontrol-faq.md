---
title: "Source control FAQ"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Source control FAQ."
relates_to:
---

# Source control FAQ

> Source: https://code.visualstudio.com/docs/sourcecontrol/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Source control FAQ.

This article answers support and compatibility questions about source control in Visual Studio Code. To perform a Git task, use the task guides. For errors and unexpected behavior, see [source control troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md). If you're setting up Git for the first time, start with the [quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md).

## Git clients and providers

### Can VS Code use GitHub Desktop for Git operations?

No. VS Code uses the [official Git distribution](https://git-scm.com/) for its built-in Git integration. Installing GitHub Desktop doesn't replace this requirement.

### Can I use Team Foundation Version Control?

The former Azure Repos extension that provided TFVC support is deprecated and is no longer available from the Marketplace. For current TFVC clients and workflows, see the [TFVC documentation](https://learn.microsoft.com/azure/devops/repos/tfvc/what-is-tfvc?view=azure-devops).

### Can I use another source control provider?

Yes. Git support is built into VS Code, and extensions can contribute support for other source control systems. Search the Extensions view (kb(workbench.view.extensions)) for @category:"scm providers".

## Authentication

### Can I use SSH authentication with VS Code?

Yes. VS Code uses the SSH configuration from your Git installation. If an SSH key has a passphrase, configure an SSH agent so Git can request or reuse the passphrase.

For platform-specific configuration, see [GitHub's SSH documentation](https://docs.github.com/authentication/connecting-to-github-with-ssh).

### How do I authenticate with an Azure DevOps organization that requires multifactor authentication?

Use [Git Credential Manager](https://github.com/GitCredentialManager/git-credential-manager), the recommended Git credential helper for Windows, macOS, and Linux. Git for Windows includes Git Credential Manager.

## GitHub

### Is GitHub Enterprise Server supported?

Yes. VS Code supports authentication with GitHub Enterprise Server. Open a local checkout of a GitHub Enterprise Server repository and follow the sign-in prompt.

The [GitHub Pull Requests and Issues extension](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) also supports GitHub Enterprise Server. Configure the extension for your server before you manage pull requests or issues.

## Common tasks

Use these focused guides for Git tasks and workflow questions:

| Task or question | Guide |
|------------------|-------|
| Choose which changes to commit | [Stage changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Undo the last commit or reverse a shared commit | [Undo a local commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) or [undo a pushed commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Remove uncommitted edits | [Discard changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Understand why a file is both staged and unstaged | [Why a file appears in both lists](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) |
| Create, rename, or delete a branch | [Work with branches](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) |
| Download or upload commits without doing both | [Choose between fetch, pull, push, and sync](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) |
| Finish or stop a merge or rebase | [Complete the operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) or [cancel an operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) |
| Understand why an ignored file still appears | [Troubleshoot ignored files](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md) |
| Inspect commits and branches | [View branch and commit history](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md) |
