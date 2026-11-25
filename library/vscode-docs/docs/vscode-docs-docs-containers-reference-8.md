---
title: "Customize the Container Tools extension: Docker Compose Down"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: Docker Compose Down."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-7.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: Docker Compose Down.

## Docker Compose Down

| Configuration Setting | Default Value |
|--|--|
| containers.commands.composeDown | ${composeCommand} ${configurationFile} down |

Supported tokens:

| Token | Description |
| -- | -- |
| ${configurationFile} | Set to -f plus the workspace-relative path to the selected Docker Compose YAML file. |
| ${composeCommand} | Set to the value of the containers.composeCommand setting if set, otherwise the extension will try to automatically determine the command to use (docker compose or docker-compose). |

## Additional supported tokens

In addition to the command-specific supported tokens, the following tokens are supported in all command templates:

| Token | Description |
| -- | -- |
| ${workspaceFolder} | The selected workspace folder path. |
| ${config:some.setting.identifier} | The value of any configuration setting, as long as it is a string, number, or boolean. These setting identifiers can be arbitrarily defined and do not need to belong to Visual Studio Code or to any extension. |
| ${env:Name} | The value of an environment variable. |
| ${command:commandID} | The string return value of a command. |
