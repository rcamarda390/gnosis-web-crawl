---
title: "Dev Containers FAQ"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Dev Containers FAQ."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-faq-2.md
---

# Dev Containers FAQ

> Source: https://code.visualstudio.com/docs/devcontainers/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dev Containers FAQ.

This article includes some of the common questions for getting the [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension up and running in different environments.

## Do "dev container definitions" define how an application is deployed?

No. A development container defines an environment in which you develop your application before you are ready to deploy. While deployment and development containers may resemble one another, you may not want to include tools in a deployment image that you use during development.

The [devcontainers/templates repository](https://github.com/devcontainers/templates) includes a set of dev container definitions for some common development environments. You can also [attach to a running container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) without setting up a dev container definition, if you prefer to use an alternate container build or deployment workflow.

## Do "dev containers definitions" define how an application is built? Like Buildpacks?

No. The [Buildpacks](https://buildpacks.io/) concept focuses on taking source code and generating deployable container images through a series of defined steps. A dev container is an environment in which you can develop your application before you are ready to build. They are therefore complementary concepts.

## I am seeing errors when trying to mount the local filesystem into a container

Right-click on the Docker task bar item. On Windows, select the Settings menu item then Resources > File Sharing and check the drive(s) where your source code is located. On macOS, select the Preferences menu item then Resources > File Sharing and make sure the folder containing your source code is under a file path specified in the list.

See [Docker Desktop for Windows tips](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md) for information on workarounds to common Docker for Windows issues.

## I'm seeing an error about a missing library or dependency

Some extensions rely on libraries not found in specific Docker images. For example, [Visual Studio Live Share](https://visualstudio.microsoft.com/services/live-share/) requires the installation of system-level dependencies, which are [listed in their documentation](https://learn.microsoft.com/visualstudio/liveshare/reference/linux#install-prerequisites-manually). The need for these dependencies may depend on the operating system (for example, specific Linux distribution) used by your Docker image. You may need to install these dependencies during the Docker build process, by adding required commands to your Dockerfile. Search the specific extension's documentation to check for dependencies and see [Installing additional software](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) for help with resolving the problem.

## Can I connect to multiple containers at once?

A VS Code window can only connect to one window currently, but you can open a new window and [attach](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) to an already running container or [use a common Docker Compose file with multiple devcontainer.json files](https://code.visualstudio.com/remote/advancedcontainers/connect-multiple-containers.md) to automate the process a bit more.

## Can I work with containers on a remote host?

Yes, see the sections on [opening a folder on a remote SSH host](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) or [Remote Tunnels host in a container](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) for information.
