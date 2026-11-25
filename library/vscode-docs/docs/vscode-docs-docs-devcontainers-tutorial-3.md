---
title: "Dev Containers tutorial: devcontainer.json (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Dev Containers tutorial: devcontainer.json (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tutorial-2.md
---

# Dev Containers tutorial

> Source: https://code.visualstudio.com/docs/devcontainers/tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Dev Containers tutorial: devcontainer.json (cont. 1).

## devcontainer.json (cont. 1)

| Option | Description |
|---|---|
| image | The name of an image in a container registry ([Docker Hub](https://hub.docker.com/), [GitHub Container Registry](https://docs.github.com/packages/guides/about-github-container-registry), [Azure Container Registry](https://azure.microsoft.com/services/container-registry/)) VS Code should use to create the dev container. <br> |
| dockerfile | Rather than referencing an image, you may instead use the dockerfile property, which is the relative path to a Dockerfile that you want to use as your image. |
| features | An object of [Dev Container Feature](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) IDs and related options to be added. |
| customizations | Configure tool-specific properties, like settings and extensions properties for VS Code. |
| settings  | Adds default settings.json values into a container/machine specific settings file, such as "terminal.integrated.defaultProfile.linux": "bash". |
| extensions  | An array of extension IDs that specify the extensions that should be installed inside the container when it is created. |
| forwardPorts  | Make a list of ports inside the container available locally. |
| portsAttributes | Set default properties for specific forwarded ports. |
| postCreateCommand  | A command string or list of command arguments to run after the container is created. |
| remoteUser  | Overrides the user that VS Code runs as in the container (along with sub-processes). Defaults to the containerUser. |

You can review the [full list](https://containers.dev/implementors/json_reference) of devcontainer.json options.

## Congratulations

Congratulations, you've successfully completed this tutorial!

This has been a brief overview of what is possible using dev containers. As a next step, we recommend checking out how you can [open an existing folder from your machine in a container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) or [opening a GitHub repository or PR in a container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md).

Check out the other Remote Development extensions.

* [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh)
* [WSL](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl)

Or get them all by installing the
[Remote Development](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.vscode-remote-extensionpack) Extension Pack.

## Troubleshooting

### Verify Docker context

If you are not using a fresh Docker install and the Dev Containers: Try a Dev Container Sample... sample encounters issues with the current context, you should check your Docker context. Fresh installs will have a 'default' context and you can set it back as the current context.

```bash
# Displays the list of contexts, '*' denotes the current context
docker context list

# Switches the list to the 'default' context
docker context use default
```
