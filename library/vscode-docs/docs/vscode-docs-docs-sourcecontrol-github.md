---
title: "Work with GitHub in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/github.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with GitHub in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-2.md
---

# Work with GitHub in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/github.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with GitHub in VS Code.

Visual Studio Code provides several ways to work with repositories, pull requests, and issues on [GitHub](https://github.com). Basic GitHub authentication and Git operations are built into VS Code. Extensions add pull request, issue, and virtual repository workflows.

Choose an integration below, or go directly to creating a pull request, reviewing a pull request, or working on an issue.

> [!TIP]
> New to Git in the editor? Complete the [source control quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) before starting a collaboration workflow.

## Choose a GitHub workflow

Choose an integration based on what you want to do:

| Goal | Capability | Requirement |
|------|------------|-------------|
| [Clone, fetch, pull, and push](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) | Built-in Git support | Install [Git](https://git-scm.com/download) and sign in when prompted. |
| Create and review pull requests or manage issues | [GitHub Pull Requests and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension | Install the extension and sign in. |
| Browse and edit without cloning | [GitHub Repositories](https://marketplace.visualstudio.com/items?itemName=github.remotehub) extension | Install the extension and sign in. Terminal, build, and debugging workflows require a different environment. |

The GitHub Pull Requests and Issues and GitHub Repositories extensions are separate. Install only the extension that supports your workflow.

## Prerequisites

For a local checkout, install [Git](https://git-scm.com/download) and [configure your commit identity](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md). To publish changes, create pull requests, or manage issues, you also need a [hosting account](https://docs.github.com/get-started/signing-up-for-github/signing-up-for-a-new-github-account).

Signing in does not grant write permission to every repository. If you can't push to the project, [create a fork](https://docs.github.com/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo), work in your fork, and open a pull request to the original project.

## Sign in to GitHub for Git operations

You don't need an extension to authenticate Git operations with GitHub. When you clone a private repository or push to a GitHub repository, VS Code prompts you to sign in. Follow the browser prompts, then return to VS Code.

Screenshot showing the GitHub authentication prompt in VS Code.

Personal access token authentication is supported for GitHub Enterprise Server. To use a personal access token, cancel the browser sign-in prompts until VS Code asks for a token. For other authentication options, see [GitHub authentication methods](https://docs.github.com/authentication/keeping-your-account-and-data-secure/about-authentication-to-github).

## Get started with GitHub Pull Requests and Issues

After you install the [GitHub Pull Requests and Issues](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension, sign in to use pull request and issue features.

1. Select the GitHub icon in the Activity Bar.

1. Select Sign In and follow the browser prompts.

Screenshot showing the sign-in button in the GitHub view.

1. Return to VS Code when authentication is complete.

If you are not redirected to VS Code, you can add your authorization token manually:

1. In the browser window, copy your authorization token.

1. In VS Code, select Signing in to github.com... in the Status Bar.

1. Paste the token and press kbstyle(Enter) to complete the sign-in process.
