---
title: "Customize the Container Tools extension: node object properties (docker-run task)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: node object properties (docker-run task)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-6.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: node object properties (docker-run task).

## node object properties (docker-run task)

| Property | Description | Default |
| --- | --- | --- |
| package | The path to the package.json file associated with the docker-run task. | The file package.json in the root workspace folder. |
| enableDebugging | Whether or not to enable debugging within the container. | false |
| inspectMode | Defines the initial interaction between the application and the debugger (default or break). <br/> The value default allows the application to run until the debugger attaches. <br/> The value break prevents the application from running until the debugger attaches. | default |
| inspectPort | The port on which debugging should occur. | 9229 |

## python object properties (docker-run task)

| Property | Description | Default |
| --- | --- | --- |
| args | Arguments passed to the Python app. | Platform dependent. Defaults of scaffolding shown above |
| debugPort | The port that the debugger will listen on. | 5678 |
| wait | Whether to wait for debugger to attach. | true |
| module | The Python module to run (only module or file should be chosen). | |
| file | The Python file to run (only module or file should be chosen). | |

## netCore object properties (docker-run task)

| Property | Description |
| --- | --- |
| appProject | The .NET project file (.csproj, .fsproj, etc.) associated with docker-run task. <br/> Required. |
| configureSsl | Whether to configure ASP.NET Core SSL certificates and other settings to enable SSL on the service in the container. |
| enableDebugging | Whether to enable the started container for debugging. This will infer additional volume mappings and other options necessary for debugging. |

## Docker Compose task

The docker-compose task in tasks.json creates and starts containers using the Docker Compose command line (CLI). The task can be used by itself, or as part of a chain of tasks to debug an application within a container.

The most important configuration setting for the docker-compose task is dockerCompose:

- The dockerCompose object specifies parameters for the Docker Compose command. Values specified by this object are applied directly to Docker Compose CLI invocation.

See property reference for full list of all task properties.

Example configuration

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Run docker-compose up",
            "type": "docker-compose",
            "dockerCompose": {
                "up": {
                    "detached": true,
                    "build": true,
                    "services": [
                      "myservice"
                    ]
                },
                "files": [
                    "${workspaceFolder}/docker-compose.yml",
                    "${workspaceFolder}/docker-compose.debug.yml"
                ]
            }
        }
    ]
}
```

## Compose task reference

Here are all properties available for configuring docker-compose task. All properties are optional unless indicated otherwise.

| Property | Description |
| --- | --- |
| dockerCompose | Options for controlling the docker-compose command executed (see below). <br/> Required. |

## dockerCompose object properties

| Property | Description | CLI Equivalent |
| --- | --- | --- |
| up | Run a docker-compose up command. <br/> Either this or down must be specified, but not both. | docker-compose up |
| down | Run a docker-compose down command. <br/> Either this or up must be specified, but not both. | docker-compose down |
| files | The list of Docker Compose YAML files to use in the docker-compose command. If not specified, the Docker Compose CLI looks for docker-compose.yml and docker-compose.override.yml. | -f <file> |
| envFile | File of environment variables read in and applied to the containers. | --env-file <file> |
| projectName | Alternate project name to use when naming and labeling Docker objects. If using an alternate project name when composing up, the same project name must be specified when composing down. | --project-name <name> |
