---
title: "Developing inside a Container: Quick start: Open a Git repository or GitHub PR in an isolated container volume (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container: Quick start: Open a Git repository or GitHub PR in an isolated container volume (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-7.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container: Quick start: Open a Git repository or GitHub PR in an isolated container volume (cont. 1).

## Quick start: Open a Git repository or GitHub PR in an isolated container volume (cont. 1)

    The list will be automatically sorted based on the contents of the folder you open. The dev container Templates displayed come from our [first-party and community index](https://containers.dev/templates), which is part of the [Dev Container Specification](https://containers.dev/). We host a set of Templates as part of the spec in the [devcontainers/templates repository](https://github.com/devcontainers/templates). You can browse the src folder of that repository to see the contents of each Template.

4. The VS Code window (instance) will reload, clone the source code, and start building the dev container. A progress notification provides status updates.

Dev Container Progress Notification

    If you pasted in a GitHub pull request URL in step 2, the PR will be automatically checked out and the [GitHub Pull Requests](https://marketplace.visualstudio.com/items?itemName=GitHub.vscode-pull-request-github) extension will be installed in the container. The extension provides additional PR related features like a PR explorer, interacting with PR comments inline, and status bar visibility.

PR status in status bar

5. After the build completes, VS Code will automatically connect to the container. You can now work with the repository source code in this independent environment as you would if you had cloned the code locally.

Note that if the container fails to come up due to something like a Docker build error, you can select Reopen in Recovery Container in the dialog that appears to go into a "recovery container" that allows you to edit your Dockerfile or other content. This opens the docker volume with the cloned repository in a minimal container and shows you the creation log. Once you are done fixing, use Reopen in Container to retry.

> Tip: Want to use a remote Docker host? See the section on opening a folder on a remote SSH host in a container for information.

## Trusting your Workspace

Visual Studio Code takes security seriously and wants to help you safely browse and edit code no matter the source or original authors. The [Workspace Trust feature](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) lets you decide whether your project folders should allow or restrict automatic code execution.

The Dev Containers extension has adopted Workspace Trust. Depending on how you open and interact with your source code, you'll be prompted to decide if you trust the code you're editing or executing at different points.

## Reopen folder in container

Setting up a dev container for an existing project requires trusting the local (or WSL) folder. You will be asked to trust the local (or WSL) folder before the window reloads.

There are a couple of exceptions to this flow:

1. When clicking on a recent entry.
2. Using the Open Folder in Container command will ask for trust after the window reloads, if trust is not already given.

## Attach to existing container

When [attaching to an existing container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md), you will be asked to confirm that attaching means you trust the container. This is only confirmed once.

Workspace trust prompt when attaching to container

## Clone repository in a volume

When cloning a repository in a container volume, you are asked to confirm that cloning a repository means you trust the repository. This is only confirmed once.

Workspace trust prompt when cloning in container volume

## Inspect volume

Inspecting a volume starts in [Restricted Mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md), and you can trust the folder inside the container.

## Docker daemon running remotely

This implies trusting [the machine the Docker daemon runs on](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md). There are no additional prompts to confirm (only those listed for the local/WSL case above).
