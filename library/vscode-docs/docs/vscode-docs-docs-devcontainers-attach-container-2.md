---
title: "Attach to a running container: Attached container configuration reference (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/attach-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Attach to a running container: Attached container configuration reference (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container-3.md
---

# Attach to a running container

> Source: https://code.visualstudio.com/docs/devcontainers/attach-container.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Attach to a running container: Attached container configuration reference (cont. 1).

## Attached container configuration reference (cont. 1)

| Property | Type | Description |
|----------|------|-------------|
| workspaceFolder | string | Sets the default path that VS Code should open when connecting to the container (which is often the path to a volume mount where the source code can be found in the container). Not set by default (an empty window is opened). |
| extensions | array | An array of extension IDs that specify the extensions that should be installed inside the container when it is created. Defaults to []. |
| settings | object | Adds default settings.json values into a container/machine specific settings file.  |
| forwardPorts | array | A list of ports that should be forwarded from inside the container to the local machine. |
| portsAttributes | object | Object that maps a port number, "host:port" value, range, or regular expression to a set of default options. See [port attributes](https://containers.dev/implementors/json_reference/#port-attributes) for available options. For example: <br />"portsAttributes": {"3000": {"label": "Application port"}} |
| otherPortsAttributes | object | Default options for ports, port ranges, and hosts that aren't configured using portsAttributes. See [port attributes](https://containers.dev/implementors/json_reference/#port-attributes) for available options. For example: <br /> "otherPortsAttributes": {"onAutoForward": "silent"} |
| remoteEnv | object | A set of name-value pairs that sets or overrides environment variables for VS Code (or sub-processes like terminals) but not the container as a whole. Environment and pre-defined variables may be referenced in the values.<br>For example: "remoteEnv": { "PATH": "${containerEnv:PATH}:/some/other/path" } |
| remoteUser | string | Overrides the user that VS Code runs as in the container (along with sub-processes like terminals, tasks, or debugging). Defaults to the user the container as a whole is running as (often root). |

## Attached container configuration reference (cont. 2)

| Property | Type | Description |
|----------|------|-------------|
| userEnvProbe | enum | Indicates the type of shell to use to "probe" for user environment variables to include in VS Code or other connected tool's processes: none, interactiveShell, loginShell, or loginInteractiveShell (default). The specific shell used is based on the default shell for the user (typically bash). For example, bash interactive shells will typically include variables set in /etc/bash.bashrc and ~/.bashrc while login shells usually include variables from /etc/profile and ~/.profile. Setting this property to loginInteractiveShell will get variables from all four files. |
| postAttachCommand | string,<br>array | A command string or list of command arguments to run after VS Code attaches to the container. Use && in a string to execute multiple commands. For example, "yarn install" or "apt-get update && apt-get install -y curl". The array syntax ["yarn", "install"] will invoke the command (in this case yarn) directly without using a shell. Not set by default. <br>Note that the array syntax will execute the command without a shell. You can [learn more](https://containers.dev/implementors/json_reference/#formatting-string-vs-array-properties) about formatting string vs array properties. |

## Variables in attached container configuration files

Variables can be referenced in certain string values in attached configuration files in the following format: ${variableName}. The following table is a list of available variables you can use.

| Variable | Properties | Description |
|----------|---------|----------------------|
| ${containerEnv:VAR_NAME} | remoteEnv | Value of an existing environment variable inside the container (in this case, VAR_NAME) once it is up and running. For example: "remoteEnv": { "PATH": "${containerEnv:PATH}:/some/other/path" } |
