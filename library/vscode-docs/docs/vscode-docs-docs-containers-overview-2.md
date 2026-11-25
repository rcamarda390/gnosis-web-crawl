---
title: "Containers in Visual Studio Code: Docker Compose"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Containers in Visual Studio Code: Docker Compose."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview.md
---

# Containers in Visual Studio Code

> Source: https://code.visualstudio.com/docs/containers/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Containers in Visual Studio Code: Docker Compose.

## Docker Compose

[Docker Compose](https://docs.docker.com/compose/) lets you define and run multi-container applications with Docker. Our [Compose Language Service](https://github.com/microsoft/compose-language-service) in the Container Tools extension gives you IntelliSense and tab completions when authoring docker-compose.yml files. Press kb(editor.action.triggerSuggest) to see a list of valid Compose directives.

Docker Compose IntelliSense

We also provide tooltips when you hover over a Docker Compose YAML attribute.

Docker Compose Tooltips

While Compose Up allows you to run all of your services at once, our new feature Compose Up - Select Services lets you select any combination of the services you want to run.

Docker Compose Up - Select Subset

Once your Compose Up command completes, navigate to the Container Explorer to view your services as a Compose Group. This allows you to start, stop, and view the logs of each service as a group.

Docker Compose Groups

## Using image registries

You can display the content and push, pull, or delete images from [Azure Container Registry](https://learn.microsoft.com/azure/container-registry), [Docker Hub](https://hub.docker.com/), [GitHub](https://github.com/), and more:

Azure Container Registry content

An image in an Azure Container Registry can be deployed to Azure App Service or Azure Container Apps directly from VS Code. See [Deploy to Azure](by-subject/vscode-docs/docs/vscode-docs-docs-containers-app-service.md) to get started. For more information about how to authenticate to and work with registries, see [Using container registries](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-container-registries.md).

## Debugging services running inside a container

You can debug services built using .NET (C#) and Node.js that are running inside a container. The extension offers custom tasks that help with launching a service under the debugger and with attaching the debugger to a running service instance. For more information, see [Debug containerized apps](by-subject/vscode-docs/docs/vscode-docs-docs-containers-debug-common.md) and [Customize the Container Tools extension](by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md).

## Azure CLI integration

You can start Azure CLI (command-line interface) in a standalone, Linux-based container with Container Images: Run Azure CLI command. This gives you access to the full Azure CLI command set in an isolated environment. For more information on available commands, see [Get started with Azure CLI](https://learn.microsoft.com/cli/azure/get-started-with-azure-cli).

## Next steps

Read on to learn more about

- [Choosing your development environment](by-subject/vscode-docs/docs/vscode-docs-docs-containers-choosing-dev-environment.md)
- [Build and run a Node.js app in a container](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node.md)
- [Build and run a .NET app in a container](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md)
- [Debug apps within Docker containers](by-subject/vscode-docs/docs/vscode-docs-docs-containers-debug-common.md)
- [Troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting.md)
