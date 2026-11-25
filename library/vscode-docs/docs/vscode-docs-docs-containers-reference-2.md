---
title: "Customize the Container Tools extension: .NET (docker-build)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension: .NET (docker-build)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-3.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension: .NET (docker-build).

## .NET (docker-build)

Minimal configuration using defaults

When you build a .NET-based image, you can omit the platform property and just set the netCore object (platform is implicitly set to netcore when netCore object is present). Note that appProject is a required property:

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Build Node Image",
            "type": "docker-build",
            "netCore": {
                "appProject": "${workspaceFolder}/project.csproj"
            }
        }
    ]
}
```

Platform defaults

For .NET-based images, the docker-build task infers the following options:

| Property | Inferred Value |
| --- | --- |
| dockerBuild.context | The root workspace folder. |
| dockerBuild.dockerfile | The file Dockerfile in the root workspace folder. |
| dockerBuild.tag | The base name of the root workspace folder. |
| dockerBuild.pull | Defaults to true in order to pull new base images before building. |

## Build task reference

Here are all properties available for configuring docker-build task. All properties are optional unless indicated otherwise.

| Property | Description |
| --- | --- |
| dockerBuild | Options for controlling the docker build command executed (see below). <br/> Required unless platform is set. |
| platform | Determines the platform: .NET (netcore) or Node.js (node) and default settings for docker build command. |
| node | Determines options specific for Node.js projects (see below). |
| python | There are no object properties for Python in the docker-build task. |
| netCore | Determines options specific for .NET projects (see below). |

## dockerBuild object properties

| Property | Description | docker build CLI Equivalent |
| --- | --- | --- |
| context | The path to the build context. <br/> Required, unless inferred from the platform. | PATH |
| dockerfile | The path to the Dockerfile. <br/> Required, unless inferred from the platform. | -f or --file |
| tag | The tag applied to the image. <br/> Required, unless inferred from the platform. | -t or --tag |
| buildArgs | Build arguments applied to the command line. This is a list of key-value pairs. | --build-arg |
| labels | Labels added to the image. This is a list of key-value pairs (a JSON object). <br/> In addition to labels specified here, a label com.microsoft.created-by, set to visual-studio-code is added to the image. This behavior can be turned off by setting includeDefaults property of the labels object to false. | --label |
| target | The target in the Dockerfile to build to. | --target |
| pull | Whether or not to pull new base images before building. | --pull |
| customOptions | Any extra parameters to add before the context argument. No attempt is made to resolve conflicts with other options or validate this option. | (any) |

## node object properties (docker-build task)

| Property | Description | Default |
| --- | --- | --- |
| package | The path to the package.json file associated with the Dockerfile and docker-build task. | The file package.json in the root workspace folder. |

## netCore object properties (docker-build task)

| Property | Description |
| --- | --- |
| appProject | The .NET project file (.csproj, .fsproj, etc.) associated with the Dockerfile and docker-build task. <br/> Required always.  |

## Docker run task

The docker-run task in tasks.json creates and starts a container using the Docker command line (CLI). The task can be used by itself, or as part of a chain of tasks to debug an application within a container.

The most important configuration settings for the docker-run task are dockerRun and platform:

- The dockerRun object specifies parameters for the Docker run command. Values specified by this object are applied directly to Docker run CLI invocation.
- The platform property is a hint that changes how the docker-run task determines Docker run defaults.

See property reference for full list of all task properties.
