---
title: "Create a Dev Container: Alternative: Repository configuration folders"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create a Dev Container: Alternative: Repository configuration folders."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-9.md
---

# Create a Dev Container

> Source: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a Dev Container: Alternative: Repository configuration folders.

## Alternative: Repository configuration folders

In some cases, you may want to create a configuration for a repository that you do not control or that you would prefer didn't have a configuration included in the repository itself. To handle this situation, you can configure a location on your local filesystem to store configuration files that will be picked up automatically based on the repository.

First, update the Dev > Containers: Repository Configuration Paths [User setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) with the local folder you want to use to store your repository container configuration files.

In the Settings editor, you can search for 'dev containers repo' to find the setting:

Repository container folders setting

Next, place your .devcontainer/devcontainer.json (and related files) in a sub folder that mirrors the remote location of the repository. For example, if you wanted to create a configuration for github.com/devcontainers/templates, you would create the following folder structure:

```
📁 github.com
    📁 devcontainers
        📁 templates
           📁 .devcontainer
```

Once in place, the configuration will be automatically picked up when using any of the Dev Containers commands. Once in the container, you can also select Dev Containers: Open Container Configuration File from the Command Palette (kbstyle(F1)) to open the related devcontainer.json file and make further edits.

The path used for looking up the configuration is derived from the output of git remote -v. If the configuration is not found when you attempt to reopen the folder in a container, check the log Dev Containers: Show Container Log in the Command Palette (kbstyle(F1)) for the list of the paths that were checked.

## Next steps

* [Attach to a Running Container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) - Attach to an already running Docker container.
* [Advanced Containers](https://code.visualstudio.com/remote/advancedcontainers/overview.md) - Find solutions to advanced container scenarios.
* [devcontainer.json reference](https://containers.dev/implementors/json_reference) - Review the devcontainer.json schema.
