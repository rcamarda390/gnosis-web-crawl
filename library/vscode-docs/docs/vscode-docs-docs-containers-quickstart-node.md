---
title: "Node.js in a container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-node.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Node.js in a container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node-2.md
---

# Node.js in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-node.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Node.js in a container.

In this guide you will learn how to:

- Create a Dockerfile file for an [Express](https://expressjs.com/) Node.js service container
- Build, run, and verify the functionality of the service
- Debug the service running within a container

## Prerequisites

- Both Docker and the VS Code Container Tools extension must be installed as described in the [overview](by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview.md)
- [Node.js](https://nodejs.org/) version 10 or later

## Create an Express Node.js application

1. Create a folder for the project.
1. Open a development command prompt in the project folder and create the project:

   ```bash
   npx express-generator
   npm install
   ```

## Add Docker files to the project

1. Open the project folder in VS Code.
1. Open the Command Palette (kb(workbench.action.showCommands)) and use Containers: Add Docker Files to Workspace... command:

Add Dockerfile to a Node.js project

1. Select Node.js when prompted for the application platform.
1. Choose the default package.json file.
1. Enter 3000 when prompted for the application port.
1. Select either Yes or No when prompted to include Docker Compose files. Compose is typically used when running multiple containers at once.

The extension creates Dockerfile and .dockerignore files. If you elected to include Docker Compose files, docker-compose.yml and docker-compose.debug.yml will be generated as well. Finally, the extension will create a set of VS Code tasks in .vscode/tasks.json for building and running the container (in both debug- and release-configurations) and a launch debug configuration in .vscode/launch.json for debugging the service within the container.

## Add an environment variable to the image

The Container Tools extension helps you author Dockerfiles by using [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) to provide auto-completions and contextual help. To see this feature in action, add an environment variable to your service image by following these steps:

1. Open the Dockerfile file.
1. Use ENV instruction to add an environment variable to the service container image.

Add an environment variable to Docker image

   Note how the Container Tools extension lists all available Dockerfile instructions and describes the syntax.

   > The Container Tools extension uses the base stage of the Dockerfile to create a debug version of the container image for your service. Put the environment variable definition in the base stage to have this variable available in both debug and release versions of the container image.
1. Save the Dockerfile file.

## Run the service locally

1. Open a terminal (kb(workbench.action.terminal.toggleTerminal)).
1. Enter npm run start to start the application:

   ```
   > express-app@0.0.0 start /Users/user/code/scratch/express-app
   > node ./bin/www
   ```

1. Open the web browser and navigate to [http://localhost:3000](http://localhost:3000). You should see a page similar to the following:

Application page in browser

1. When done testing, type kbstyle(Ctrl+C) in the terminal.

## Build the service image

1. Open the Command Palette (kb(workbench.action.showCommands)) and select the Container Images: Build Image... command.
1. Open the Container Explorer and verify that the new image is visible in the Images view:

Verify Docker image exists

## Run the service container

1. Right-click on the image built in the previous section and select Run or Run Interactive. The container should start and you should be able to see it in the Containers view:

Running service container

1. Open the web browser and navigate to [http://localhost:3000](http://localhost:3000). You should see a page similar to the following:

Application page in browser

1. When done testing, right-click the container in the Containers view and select Stop.
