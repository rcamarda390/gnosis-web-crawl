---
title: "Debug containerized apps"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/debug-common.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Debug containerized apps."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-debug-common-2.md
---

# Debug containerized apps

> Source: https://code.visualstudio.com/docs/containers/debug-common.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Debug containerized apps.

The Container Tools extension provides more support for debugging applications within containers, such as scaffolding launch.json configurations for attaching a debugger to applications running within a container.

The Container Tools extension provides a docker debug configuration provider that manages how VS Code will launch an application and/or attach a debugger to the application in a running container. This provider is configured via entries within launch.json, with configuration being specific to each application platform supported by the provider.

The Container Tools extension currently supports debugging Node.js, Python, and .NET applications within containers.

## Requirements

Scaffolding or pasting a launch configuration into launch.json is not sufficient to build and debug a container. To successfully run a container launch configuration, you must have:

- A Dockerfile.
- docker-build and docker-run tasks in tasks.json.
- A launch configuration that invokes these tasks.

We recommend using the Containers: Add Docker Files to Workspace... command to create these items, if none of these assets already exist. If you already have a functional Dockerfile, we recommend using the Containers: Initialize for container debugging command to scaffold a launch configuration and container-related tasks.

## Node.js

More information about debugging Node.js applications within containers can be found at [Debug Node.js within a container](https://code.visualstudio.com/docs/containers/debug-node.md).

Example launch.json configuration for debugging a Node.js application:

```json
{
    "configurations": [
        {
            "name": "Containers: Node.js Launch",
            "type": "docker",
            "request": "launch",
            "preLaunchTask": "docker-run: debug",
            "platform": "node"
        }
    ]
}
```

## Python

More information about debugging Python applications within containers can be found at [Debug Python within a container](https://code.visualstudio.com/docs/containers/debug-python.md).

Example launch.json configuration for debugging a Python application:

```json
{
  "configurations": [
    {
      "name": "Containers: Python - Django",
      "type": "docker",
      "request": "launch",
      "preLaunchTask": "docker-run: debug",
      "python": {
        "pathMappings": [
          {
            "localRoot": "${workspaceFolder}",
            "remoteRoot": "/app"
          }
        ],
        "projectType": "django"
      }
    }
  ]
}
```

## .NET

You can choose between two ways of building and debugging your project within containers:

- With .NET SDK: If you are familiar with MSBuild or want to containerize your project without a Dockerfile, this is the recommended choice.
  >Note: This option is only available for .NET SDK 7 and above and uses the dotnet publish command to build the image.

- With a Dockerfile: If you prefer customizing your project with a Dockerfile, choose this option.

For more details about these two options, refer to [Debug .NET within containers](https://code.visualstudio.com/docs/containers/debug-netcore.md).

Example launch.json configuration for debugging a .NET application using Dockerfile:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Containers: .NET Launch",
            "type": "docker",
            "request": "launch",
            "preLaunchTask": "Run Container",
            "netCore": {
                "appProject": "${workspaceFolder}/project.csproj"
            }
        }
    ]
}
```

## Configuration reference

| Property | Description |
| --- | --- |
| containerName | Name of the container used for debugging. |
| dockerServerReadyAction | Options for launching a browser to the container. Similar to serverReadyAction, but replaces container ports with host ports. |
| removeContainerAfterDebug | Whether to remove the debug container after debugging. |
| platform | The target platform for the application. Can be netCore or node. |
| netCore | Options for debugging .NET projects in containers. |
| node | Options for debugging Node.js projects in containers. |
| python | Options for debugging Python projects in containers. |
