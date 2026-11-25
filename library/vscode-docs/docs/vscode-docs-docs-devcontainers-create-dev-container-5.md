---
title: "Create a Dev Container: Automate dev container creation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create a Dev Container: Automate dev container creation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-6.md
---

# Create a Dev Container

> Source: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a Dev Container: Automate dev container creation.

## Automate dev container creation

Rather than creating a .devcontainer by hand, selecting the Dev Containers: Add Dev Container Configuration Files... command from the Command Palette (kbstyle(F1)) will add the needed files to your project as a starting point, which you can further customize for your needs.

The command lets you pick a pre-defined container configuration from a list based on your folder's contents:

Add a dev container config

The predefined container configurations you can pick from come from our [first-party and community index](https://containers.dev/templates), which is part of the [Dev Container Specification](https://containers.dev/). We host a set of Templates as part of the spec in the [devcontainers/templates repository](https://github.com/devcontainers/templates). You can browse the src folder of that repository to see the contents of each Template.

At the end of using Dev Containers: Add Dev Container Configuration Files..., you'll be shown the list of available features, which are tools and languages you can easily drop into your dev container. Dev Containers: Configure Container Features allows you to update an existing configuration.

Dev container features in Command Palette

You can also reuse an existing Dockerfile:

Select Dockerfile

Now that you have a devcontainer.json and Dockerfile, let's see the general process for editing container configuration files.

## Full configuration edit loop

Editing your container configuration is easy. Since rebuilding a container will "reset" the container to its starting contents (except for data in bind mounts or volumes), VS Code does not automatically rebuild if you edit a container configuration file (devcontainer.json, Dockerfile, and docker-compose.yml). Instead, there are several commands that can be used to make editing your configuration easier.

Here is the typical edit loop using these commands:

Container edit loop illustration

1. Start with Dev Containers: Add Dev Container Configuration Files... in the Command Palette (kbstyle(F1)).
2. Edit the contents of the .devcontainer folder as required.
3. Try it with Dev Containers: Reopen in Container.
4. If you see an error, select Open Folder Locally in the dialog that appears.
5. After the window reloads, a copy of the build log will appear in the console so you can investigate the problem. Edit the contents of the .devcontainer folder as required. (You can also use the Dev Containers: Show Container Log command to see the log again if you close it.)
6. Run Dev Containers: Rebuild and Reopen in Container and jump to step 4 if needed.

If you already have a successful build, you can still edit the contents of the .devcontainer folder as required when connected to the container and then select Dev Containers: Rebuild Container in the Command Palette (kbstyle(F1)) so the changes take effect.

You can also iterate on your container when using the Dev Containers: Clone Repository in Container Volume command.

## Full configuration edit loop (cont. 1)

1. Start with Dev Containers: Clone Repository in Container Volume in the Command Palette (kbstyle(F1)). If the repository you enter does not have a devcontainer.json in it, you'll be asked to select a starting point.
2. Edit the contents of the .devcontainer folder as required.
3. Try it with Dev Containers: Rebuild Container.
4. If you see an error, select Open in Recovery Container in the dialog that appears.
5. Edit the contents of the .devcontainer folder as required in this "recovery container."
6. Use Dev Containers: Reopen in Container and jump to step 4 if you still hit problems.
