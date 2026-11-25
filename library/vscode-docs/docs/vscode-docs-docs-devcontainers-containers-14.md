---
title: "Developing inside a Container: Advanced container configuration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container: Advanced container configuration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-13.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container: Advanced container configuration.

## Advanced container configuration

See the [Advanced container configuration](https://code.visualstudio.com/remote/advancedcontainers/overview.md) articles for information on the following topics:

* [Adding environment variables](https://code.visualstudio.com/remote/advancedcontainers/environment-variables.md)
* [Adding another local file mount](https://code.visualstudio.com/remote/advancedcontainers/add-local-file-mount.md)
* [Changing or removing the default source code mount](https://code.visualstudio.com/remote/advancedcontainers/change-default-source-mount.md)
* [Improving container disk performance](https://code.visualstudio.com/remote/advancedcontainers/improve-performance.md)
* [Adding a non-root user to your dev container](https://code.visualstudio.com/remote/advancedcontainers/add-nonroot-user.md)
* [Setting the project name for Docker Compose](https://code.visualstudio.com/remote/advancedcontainers/set-docker-compose-project-name.md)
* [Using Docker or Kubernetes from inside a container](https://code.visualstudio.com/remote/advancedcontainers/use-docker-kubernetes.md)
* [Connecting to multiple containers at once](https://code.visualstudio.com/remote/advancedcontainers/connect-multiple-containers.md)
* [Developing inside a container on a remote Docker Machine or SSH host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md)
* [Reducing Dockerfile build warnings](https://code.visualstudio.com/remote/advancedcontainers/reduce-docker-warnings.md)
* [Sharing git credentials with your container](https://code.visualstudio.com/remote/advancedcontainers/sharing-git-credentials.md)

## devcontainer.json reference

There is a full [devcontainer.json reference](https://containers.dev/implementors/json_reference), where you can review the file schema to help you customize your development containers and control how you attach to running containers.

## Questions or feedback

* See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md) or the [FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-faq.md).
* Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
* Add a [feature request](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
* Create a [Dev Container Template](https://containers.dev/templates) or [Feature](https://containers.dev/features) for others to use.
* Review and provide feedback on the [Development Containers Specification](https://containers.dev/).
* Contribute to [our documentation](https://github.com/microsoft/vscode-docs) or [VS Code itself](https://github.com/microsoft/vscode).
* See our [CONTRIBUTING](https://aka.ms/vscode-remote/contributing) guide for details.

## Troubleshooting

### Unable to write file (NoPermissions (FileSystemError))

You might encounter this issue when you run dev containers in the following configuration:

* Docker Desktop running with Windows Subsystem for Linux (WSL) backend
* [Enhanced Container Isolation](https://docs.docker.com/security/for-admins/hardened-desktop/enhanced-container-isolation/) (ECI) enabled

Check [issue #8278](https://github.com/microsoft/vscode-docs/issues/8278) for a potential workaround.

## Next steps

* [Attach to a Running Container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) - Attach to an already running Docker container.
* [Create a Development Container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) - Create a custom container for your work environment.
* [Advanced Containers](https://code.visualstudio.com/remote/advancedcontainers/overview.md) - Find solutions to advanced container scenarios.
* [devcontainer.json reference](https://containers.dev/implementors/json_reference) - Review the devcontainer.json schema.
