---
title: "Developing inside a Container: Managing extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/containers.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing inside a Container: Managing extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers-11.md
---

# Developing inside a Container

> Source: https://code.visualstudio.com/docs/devcontainers/containers.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing inside a Container: Managing extensions.

## Managing extensions

VS Code runs extensions in one of two places: locally on the UI / client side, or in the container. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside a particular container. This allows you to install only the extensions you need for a given task in a container and seamlessly switch your entire tool-chain just by connecting to a new container.

If you install an extension from the Extensions view, it will automatically be installed in the correct location. You can tell where an extension is installed based on the category grouping. There will be a Local - Installed category and also one for your container.

Workspace Extension Category

Local Extension Category

> Note: If you are an extension author and your extension is not working properly or installs in the wrong place, see [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

Local extensions that actually need to run remotely will appear Disabled in the Local - Installed category. Select Install to install an extension on your remote host.

Disabled Extensions w/Install Button

You can also install all locally installed extensions inside the Dev Container by going to the Extensions view and selecting Install Local Extensions in Dev Container: {Name} using the cloud button at the right of the Local - Installed title bar. This will display a dropdown where you can select which locally installed extensions to install in your container.

Install all extensions

However, some extensions may require you to [install additional software](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) in the container. Consult extension documentation for details if you encounter issues.

## Adding an extension to devcontainer.json

While you can edit your [devcontainer.json](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) file by hand to add a list of extension IDs, you can also right-click on any extension in the Extensions view and select Add to devcontainer.json.

Add to devcontainer.json menu

## Opt out of extensions

If a base image or Feature configures an extension that you do not want installed in your dev container, you can opt out by listing the extension with a minus sign. For example:

```json
{
    "image": "mcr.microsoft.com/devcontainers/typescript-node:1-20-bookworm",
    "customizations": {
        "vscode": {
            "extensions": [
                "-dbaeumer.vscode-eslint"
            ]
        }
    }
}
```

## "Always installed" extensions

If there are extensions that you would like always installed in any container, you can update the setting(dev.containers.defaultExtensions) User [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). For example, if you wanted to install the [GitLens](https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens) and [Resource Monitor](https://marketplace.visualstudio.com/items?itemName=mutantdino.resourcemonitor) extensions, you would specify their extension IDs as follows:

```json
"dev.containers.defaultExtensions": [
    "eamodio.gitlens",
    "mutantdino.resourcemonitor"
]
```
