---
title: "Create a Dev Container: Rebuild (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create a Dev Container: Rebuild (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-5.md
---

# Create a Dev Container

> Source: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a Dev Container: Rebuild (cont. 1).

## Rebuild (cont. 1)

Rather than referencing an image directly in devcontainer.json or installing software via the postCreateCommand or postStartCommand, an even more efficient practice is to use a Dockerfile.

#### Preserve chat sessions across rebuilds

feature(dev-container-state-volume)

Keep container-stored chat sessions, including Copilot CLI sessions, across rebuilds with a persistent state volume. The volume stores user and agent state separately from the container.

To try this feature, use VS Code Insiders. For the editor workflow, also install the pre-release Dev Containers extension, version 0.474.0 or later.

> [!CAUTION]
> Enabling this feature doesn't add a volume to an existing container. The first rebuild adds the volume but still loses session data stored only in the old container. Subsequent rebuilds preserve state saved on the volume. This feature doesn't recover sessions already lost.

In User settings, enable the setting for the interface you use:

| Interface | Setting |
|---|---|
| Editor window with the Dev Containers extension | setting(dev.containers.stateVolume.enabled) |
| Agents window | setting(chat.agentHost.devContainer.stateVolume.enabled) |

Both settings are off by default. Enable both if you create containers through both interfaces. These are user settings, not properties of devcontainer.json.

Create a new container with the setting enabled, then start your chat sessions. When that container is rebuilt or replaced for the same project, open the sessions list to continue the saved conversations.

The state volume remains when the container is removed. Don't delete it if you need the saved sessions. Turning the setting off doesn't move state back into the container, and a later rebuild with it off can leave the volume unused. The state volume isn't a backup of all container files.

## Dockerfile

A Dockerfile will also live in the .devcontainer folder. You can replace the image property in devcontainer.json with dockerfile:

```json
{
    "build": { "dockerfile": "Dockerfile" },

    "customizations": {
        "vscode": {
            "extensions": [
                "dbaeumer.vscode-eslint"
            ]
        }
    },

    "forwardPorts": [ 3000 ]
}
```

When you make changes like installing new software, changes made in the Dockerfile will persist even upon a rebuild of the dev container.

In your Dockerfile, use FROM to designate the image, and the RUN instruction to install any software. You can use && to string together multiple commands.

```docker
FROM mcr.microsoft.com/devcontainers/javascript-node:0-18
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install git
```

> Note: The DEBIAN_FRONTEND export avoids warnings when you go on to work with your container.
