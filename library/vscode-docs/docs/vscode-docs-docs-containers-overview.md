---
title: "Containers in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Containers in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview-2.md
---

# Containers in Visual Studio Code

> Source: https://code.visualstudio.com/docs/containers/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Containers in Visual Studio Code.

The [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) extension makes it easy to build, manage, and deploy containerized applications in Visual Studio Code.

This page provides an overview of the Container Tools extension capabilities; use the side menu to learn more about topics of interest. If you are just getting started with container development, try the [Docker tutorial](https://learn.microsoft.com/visualstudio/docker/tutorials/docker-tutorial) first to understand key Docker concepts.

## Installation

[Install Docker](https://docs.docker.com/install/) on your machine and add it to the system path.

On Linux, you should also [enable Docker CLI for the non-root user account](https://docs.docker.com/install/linux/linux-postinstall/#manage-docker-as-a-non-root-user) that will be used to run VS Code.

To install the extension, open the Extensions view (kb(workbench.view.extensions)), search for container tools to filter results and select the Container Tools extension authored by Microsoft.

Select Container Tools extension <!-- TODO: image needs updating -->

## Editing Docker files

You can get [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) by clicking kb(editor.action.triggerSuggest) when editing your Dockerfile and docker-compose.yml files, with completions and syntax help for common commands.

IntelliSense for Dockerfiles

In addition, you can use the Problems panel (kb(workbench.actions.view.problems)) to view common errors for Dockerfile and docker-compose.yml files.

## Generating Docker files

You can add Docker files to your workspace by opening the Command Palette (kb(workbench.action.showCommands)) and using Containers: Add Docker Files to Workspace command. The command will generate Dockerfile and .dockerignore files and add them to your workspace. The command will also ask you if you want to add Docker Compose files as well, but this is optional.

The extension can scaffold Docker files for most popular development languages (C#, Node.js, Python, Ruby, Go, and Java) and customizes the generated Docker files accordingly. When these files are created, we also create the necessary artifacts to provide debugging support for Node.js, Python, and .NET (C#).

## Container Explorer

The Container Tools extension contributes a Container Explorer view to VS Code. The Container Explorer lets you examine and manage container assets: containers, images, volumes, networks, and container registries. If you are signed in to your Microsoft account and it has access to Azure subscriptions, you can browse your Azure Container Registries as well.

The right-click menu provides access to commonly used commands for each type of asset.

Container Explorer context menu

You can rearrange the Container Explorer panes by dragging them up or down with a mouse and use the context menu to hide or show them.

Customize Container Explorer

## Container commands

Many of the most common container-related commands are built right into the Command Palette:

Container commands

You can run commands to manage [images](https://docs.docker.com/engine/reference/commandline/image/), [networks](https://docs.docker.com/engine/reference/commandline/network/), [volumes](https://docs.docker.com/engine/reference/commandline/volume/), [image registries](https://docs.docker.com/engine/reference/commandline/push/), and [Docker Compose](https://docs.docker.com/compose/reference/overview/). In addition, the Containers: Prune System command will remove stopped containers, dangling images, and unused networks and volumes.
