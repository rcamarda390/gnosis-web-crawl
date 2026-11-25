---
title: "Developing inside a Container: Open an existing workspace in a container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container: Open an existing workspace in a container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-6.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container: Open an existing workspace in a container.

## Open an existing workspace in a container

You can also follow a similar process to open a [VS Code multi-root workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) in a single container if the workspace only references relative paths to sub-folders of the folder the .code-workspace file is in (or the folder itself).

You can either:

* Use the Dev Containers: Open Workspace in Container... command.
* Use File > Open Workspace... once you have opened a folder that contains a .code-workspace file in a container.

Once connected, you may want to add the .devcontainer folder to the workspace so you can easily edit its contents if it is not already visible.

Also note that, while you cannot use multiple containers for the same workspace in the same VS Code window, you can use [multiple Docker Compose managed containers at once](https://code.visualstudio.com/remote/advancedcontainers/connect-multiple-containers.md) from separate windows.

## Quick start: Open a Git repository or GitHub PR in an isolated container volume

While you can open a locally cloned repository in a container, you may want to work with an isolated copy of a repository for a PR review or to investigate another branch without impacting your work.

Repository Containers use isolated, local Docker volumes instead of binding to the local filesystem. In addition to not polluting your file tree, local volumes have the added benefit of improved performance on Windows and macOS. (See Advanced Configuration [Improve disk performance](https://code.visualstudio.com/remote/advancedcontainers/improve-performance.md) article for information on how to use these types of volumes in other scenarios.)

For example, follow these steps to open one of the "try" repositories in a Repository Container:

1. Start VS Code and run Dev Containers: Clone Repository in Container Volume... from the Command Palette (kbstyle(F1)).

2. Enter microsoft/vscode-remote-try-node (or one of the other "try" repositories), a Git URI, a GitHub branch URL, or a GitHub PR URL in the input box that appears and press kbstyle(Enter).

Input box with a repository name in it

    > Tip: If you choose a private repository, you may want to set up a credential manager or add your SSH keys to your SSH agent. See [Sharing Git credentials with your container](https://code.visualstudio.com/remote/advancedcontainers/sharing-git-credentials.md).

3. If your repository does not have a .devcontainer/devcontainer.json file in it, you'll be asked to pick a starting point from a filterable list or an existing [Dockerfile](https://docs.docker.com/engine/reference/builder/) or [Docker Compose file](https://docs.docker.com/compose/compose-file/#compose-file-structure-and-examples) (if one exists).

    > Note: When using Alpine Linux containers, some extensions may not work due to glibc dependencies in native code inside the extension.

Select a node Dev Container Template
