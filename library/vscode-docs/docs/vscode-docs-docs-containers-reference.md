---
title: "Customize the Container Tools extension"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize the Container Tools extension."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference-2.md
---

# Customize the Container Tools extension

> Source: https://code.visualstudio.com/docs/containers/reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the Container Tools extension.

The Container Tools extension includes several Visual Studio Code tasks to control the behavior of Docker build and run, and form the basis of container startup for debugging.

The tasks allow for a great deal of control and customization. The final configuration is a combination of general defaults, platform-specific defaults (such as Node.js, Python, or .NET), and user input. User input takes precedence when it conflicts with defaults.

All common features of Visual Studio Code tasks (for example, grouping tasks into compound tasks) are supported by Container Tools extension tasks. For more information on common task features and properties, see the Visual Studio Code [custom task](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) documentation.

## Docker build task

The docker-build task builds images using the Docker command line (CLI). The task can be used by itself, or as part of a chain of tasks to run and/or debug an application within a container.

The most important configuration settings for the docker-build task are dockerBuild and platform:

- The dockerBuild object specifies parameters for the Docker build command. Values specified by this object are applied directly to Docker build CLI invocation.
- The platform property is a hint that changes how the docker-build task determines Docker build defaults.

See property reference for full list of all task properties.

## Platform support

While the docker-build task in tasks.json can be used to build any image, the extension has explicit support (and simplified configuration) for Node.js, Python, and .NET Core.

## Node.js (docker-build)

Minimal configuration using defaults

A Node.js-based image with no specific platform options can just set the platform property to node:

```json
{
  "version": "2.0.0",
  "tasks": [
      {
          "label": "Build Node Image",
          "type": "docker-build",
          "platform": "node"
      }
  ]
}
```

Platform defaults

For Node.js-based images, the docker-build task infers the following options:

| Property | Inferred Value |
| --- | --- |
| dockerBuild.context | The same directory in which the package.json resides. |
| dockerBuild.dockerfile | The file Dockerfile in the same directory as the package.json resides. |
| dockerBuild.tag | The application's name property in package.json (if defined), else the base name of the folder in which package.json resides. |
| dockerBuild.pull | Defaults to true in order to pull new base images before building. |

## Python (docker-build)

Minimal configuration using defaults

A Python-based image with no specific platform options can just set the platform property to python:

```json
{
  "tasks": [
      {
      "type": "docker-build",
      "label": "docker-build",
      "platform": "python"
    }
  ]
}
```

Platform defaults

For Python-based images, the docker-build task infers the following options:

| Property | Inferred Value |
| --- | --- |
| dockerBuild.context | The default context is the workspace folder. |
| dockerBuild.dockerfile | The default Dockerfile path will be in the root of the workspace folder. |
| dockerBuild.tag | The base name of the root workspace folder. |
| dockerBuild.pull | Defaults to true in order to pull new base images before building. |
