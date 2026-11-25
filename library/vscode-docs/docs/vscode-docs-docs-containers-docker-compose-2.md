---
title: "Use Docker Compose: Add new containers to your projects"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/docker-compose.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Docker Compose: Add new containers to your projects."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-3.md
---

# Use Docker Compose

> Source: https://code.visualstudio.com/docs/containers/docker-compose.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Docker Compose: Add new containers to your projects.

## Add new containers to your projects

If you want to add another app or service, you can run Containers: Add Docker Compose Files to Workspace again, and choose to overwrite the existing docker-compose files, but you'll lose any customization in those files. If you want to preserve changes to the compose files, you can manually modify the docker-compose.yml file to add the new service. Typically, you can copy the existing service section, paste it to create a new entry, and change the names as appropriate for the new service.

You can run the Containers: Add Docker Files to Workspace command again to generate the Dockerfile for a new app. While each app or service has its own Dockerfile, there's typically one docker-compose.yml and one docker-compose.debug.yml file per workspace.

In Python projects, you have the Dockerfile, .dockerignore, docker-compose*.yml files all in the root folder of the workspace. When you add another app or service, move the Dockerfile into the app's folder.

In Node.js projects, the Dockerfile and .dockerignore files will be next to the package.json for that service.

For .NET, the folder structure is already set up to handle multiple projects when you create the Docker Compose files, .dockerignore and docker-compose*.yml are placed in the workspace root (for example, if the project is in src/project1, then the files are in src), so when you add another service, you create another project in a folder, say project2, and recreate or modify the docker-compose files as described previously.

## Debug

First, refer to the debugging documentation for your target platform, to understand the basics on debugging in containers with VS Code:

- [Node.js debugging](https://code.visualstudio.com/docs/containers/debug-node.md)
- [Python Container debugging](https://code.visualstudio.com/docs/containers/debug-python.md)
- [.NET debugging](https://code.visualstudio.com/docs/containers/debug-netcore.md)

If you want to debug in Docker Compose, run the command Containers: Compose Up using one of the two Docker Compose files as described in the previous section, and then attach using the appropriate Attach launch configuration. Launching directly using the normal launch configuration does not use Docker Compose.

Create an Attach [launch configuration](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md). This is a section in launch.json. The process is mostly manual, but in some cases, the Container Tools extension can help by adding a pre-configured launch configuration that you can use as a template and customize. The process for each platform (Node.js, Python, and .NET) is described in the following sections.
