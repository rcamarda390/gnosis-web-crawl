---
title: "ASP.NET Core in a container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-aspnet-core.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use ASP.NET Core in a container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core-2.md
---

# ASP.NET Core in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-aspnet-core.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ASP.NET Core in a container.

In this guide you will learn how to:

- Create a Dockerfile file describing a simple .NET Core service container.
- Build, run, and verify the functionality of the service.
- Debug the service running as a container.

## Prerequisites

- Docker and the VS Code Container Tools extension must be installed as described on the [overview](by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview.md).
- For .NET development, install [.NET SDK](https://dotnet.microsoft.com/download).
- Microsoft [C# for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp) extension.

## Create a .NET Web API project

1. Create a folder for the project.
1. Open developer command prompt in the project folder and initialize the project:

   ```bash
   dotnet new webapi --no-https
   ```

## Add Docker files to the project

1. Open the project folder in VS Code.
1. Wait for the C# extension to prompt you to add required assets for build and debug, and choose Yes. You can also open the Command Palette (kb(workbench.action.showCommands)) and use the .NET: Generate Assets for Build and Debug command.
1. Open Command Palette (kb(workbench.action.showCommands)) and use Containers: Add Docker Files to Workspace... command:

Add Dockerfile to a .NET project

1. Use .NET: ASP.NET Core when prompted for application platform.
1. Choose Windows or Linux when prompted to choose the operating system.
    > Windows is only applicable if your Docker installation is configured to use Windows containers.
1. You will be asked if you want to add Docker Compose files. We will not use Docker Compose in this tutorial, so both "Yes" and "No" answers are fine.
1. Change the port for application endpoint to 5000.
1. Dockerfile and .dockerignore files are added to the workspace.

   The extension will also create a set of VS Code tasks for building and running the container (in both debug- and release configuration, four tasks in total), and a debugging configuration for launching the container in debug mode.

## Build the application

1. Open terminal prompt (kb(workbench.action.terminal.toggleTerminal)).
1. Issue dotnet build command to build the application:

   ```
   PS C:\source\repos\net> dotnet build
   MSBuild version 17.4.0-preview-22470-08+6521b1591 for .NET
     Determining projects to restore...
     All projects are up-to-date for restore.
     net -> C:\source\repos\net\bin\Debug\net7.0\net.dll

   Build succeeded.
       0 Warning(s)
       0 Error(s)

   Time Elapsed 00:00:08.96
   ```

## Add an environment variable to the image

You can use the Container Tools extension to author Docker files. The extension provides completions and contextual help. To see these capabilities add an environment variable to your service image by following these steps:

1. Open the Dockerfile file.
1. Use ENV instruction to add an environment variable to the service container image. The instruction should be placed in the base stage of the Dockerfile (the first stage in the file). Set the ASPNETCORE_URLS variable to http://*:5000:

Add an environment variable to Docker image

   Note how the Container Tools extension lists all available Dockerfile instructions and describes the syntax.

   > The Container Tools extension uses the base stage of the Dockerfile to create a debug version of the container image for your service. Put the ASPNETCORE_URLS environment variable definition in the base stage to have this variable available in both debug and release versions of the container image.
1. Save the Dockerfile file.

## Build the image

1. Open the Command Palette (kb(workbench.action.showCommands)) and issue Container Images: Build Image... command.
1. Open the Container Explorer and verify that the new image is visible in the Images tree:

Verify Docker image exists
