---
title: "Developing inside a Container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-2.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container.

The Visual Studio Code Dev Containers extension lets you use a container as a full-featured development environment. It allows you to open any folder inside (or mounted into) a container and take advantage of Visual Studio Code's full feature set. A devcontainer.json file in your project tells VS Code how to access (or create) a development container with a well-defined tool and runtime stack. This container can be used to run an application or to separate tools, libraries, or runtimes needed for working with a codebase.

Workspace files are mounted from the local file system or copied or cloned into the container. Extensions are installed and run inside the container, where they have full access to the tools, platform, and file system. This means that you can seamlessly switch your entire development environment just by connecting to a different container.

Container Architecture

This lets VS Code provide a local-quality development experience including full IntelliSense (completions), code navigation, and debugging regardless of where your tools (or code) are located.

The Dev Containers extension supports two primary operating models:

* You can use a container as your full-time development environment
* You can [attach to a running container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) to inspect it.

> Note: The Dev Containers extension supports the open Dev Containers Specification, which empowers anyone in any tool to configure a consistent dev environment. You can learn more in our [dev container FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-faq.md) and on the specification's site [containers.dev](https://containers.dev/).

## Getting started

> Note: You can learn how to get up-and-running quickly with dev containers in the introductory [Dev Containers tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tutorial.md).

## System requirements

Local / Remote Host:

You can use Docker with the Dev Containers extension in a few ways, including:

* Docker installed locally.
* Docker installed on a remote environment.
* Other Docker compliant CLIs, installed locally or remotely.
  * While other CLIs may work, they are not officially supported. Note that [attaching to a Kubernetes cluster](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) only requires a properly configured [kubectl CLI](https://kubernetes.io/docs/reference/kubectl/overview/).

You can learn more in the [alternative Docker options doc](https://code.visualstudio.com/remote/advancedcontainers/docker-options.md).

Below are some specific ways you can configure Docker on a local or remote host:

* Windows: [Docker Desktop](https://www.docker.com/products/docker-desktop) 2.0+ on Windows 10 Pro/Enterprise. Windows 10 Home (2004+) requires Docker Desktop 2.3+ and the [WSL 2 back-end](https://aka.ms/vscode-remote/containers/docker-wsl2). (Docker Toolbox is not supported. Windows container images are not supported.)
* macOS:  [Docker Desktop](https://www.docker.com/products/docker-desktop) 2.0+.
* Linux: [Docker CE/EE](https://docs.docker.com/install/#supported-platforms) 18.06+ and [Docker Compose](https://docs.docker.com/compose/install) 1.21+. (The Ubuntu snap package is not supported.)
* Remote hosts: 1 GB RAM is required, but at least 2 GB RAM and a 2-core CPU is recommended.

Containers:

* x86_64 / ARMv7l (AArch32) / ARMv8l (AArch64) Debian 9+, Ubuntu 16.04+, CentOS / RHEL 7+
* x86_64 Alpine Linux 3.9+

Other glibc based Linux containers may work if they have [needed Linux prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md).
