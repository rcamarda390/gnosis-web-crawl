---
title: "Customize the Container Tools extension: Docker Build"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: Docker Build."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-8.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: Docker Build.

## Docker Build

| Configuration Setting | Default Value |
|--|--|
| docker.commands.build | ${containerCommand} build --rm -f "${dockerfile}" -t ${tag} "${context}" |

Supported tokens:

| Token | Description |
| -- | -- |
| ${containerCommand} | The CLI command / executable used to execute container commands. |
| ${dockerfile} | The workspace-relative path of the selected Dockerfile. |
| ${tag} | The value entered/confirmed by the user upon invoking the build command. If previously built, defaults to the previously entered value for that Dockerfile. |
| ${context} | If set, the value of the containers.imageBuildContextPath configuration setting. Otherwise, the workspace-relative folder in which the Dockerfile resides. |

> Note: If the containers.commands.build setting does not contain the ${tag} token, the user will not be prompted to enter/confirm a tag.

> Note: The match regular expression will be compared against the selected Dockerfile name and the workspace folder name.

## Docker Run

| Configuration Setting | Default Value |
|--|--|
| containers.commands.run | ${containerCommand} run --rm -d ${exposedPorts} ${tag} |
| containers.commands.runInteractive | ${containerCommand} run --rm -it ${exposedPorts} ${tag} |

Supported tokens:

| Token | Description |
| -- | -- |
| ${containerCommand} | The CLI command / executable used to execute container commands. |
| ${exposedPorts} | Generated from the list of exposed ports in the image (ultimately from the Dockerfile), where each exposed port is mapped to the same port on the local machine.  For example, "EXPOSE 5000 5001" would generate "-p 5000:5000 -p 5001:5001". |
| ${tag} | The full tag of the selected image. |

> Note: The match regular expression will be compared against the full tag of the selected image.

## Container Attach

| Configuration Setting | Default Value |
|--|--|
| containers.commands.attach | ${containerCommand} exec -it ${containerId} ${shellCommand}

Supported tokens:

| Token | Description |
| -- | -- |
| ${containerCommand} | The CLI command / executable used to execute container commands. |
| ${containerId} | The ID of the container to attach to. |
| ${shellCommand} | If bash is present in the container, it is substituted here, otherwise sh. In Windows containers, cmd is always used. |

> Note: The match regular expression will be compared against the container name and full tag of the container image.

## Container Logs

| Configuration Setting | Default Value |
|--|--|
| containers.commands.logs | ${containerCommand} logs -f ${containerId}

Supported tokens:

| Token | Description |
| -- | -- |
| ${containerCommand} | The CLI command / executable used to execute container commands. |
| ${containerId} | The ID of the container to view the logs for. |

> Note: The match regular expression will be compared against the container name and full tag of the container image.

## Docker Compose Up

| Configuration Setting | Default Value |
|--|--|
| containers.commands.composeUp | ${composeCommand} ${configurationFile} up ${detached} ${build} |

Supported tokens:

| Token | Description |
| -- | -- |
| ${configurationFile} | Set to -f plus the workspace-relative path to the selected Docker Compose YAML file. |
| ${detached} | Set to -d if the configuration setting containers.composeDetached is set to true. Otherwise, set to "". |
| ${build} | Set to --build if the configuration setting containers.composeBuild is set to true. Otherwise, set to "". |
| ${serviceList} | If specified, prompts for a subset of the services to start when the command is run. |
| ${profileList} | If specified and the Docker Compose YAML file contains profiles, prompts for a subset of the profiles to start when the command is run. |
| ${composeCommand} | Set to the value of the containers.composeCommand setting if set, otherwise the extension will try to automatically determine the command to use (docker compose or docker-compose). |
