---
title: "Use Docker Compose: Node.js"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/docker-compose.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Docker Compose: Node.js."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-4.md
---

# Use Docker Compose

> Source: https://code.visualstudio.com/docs/containers/docker-compose.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Docker Compose: Node.js.

## Node.js

1. On the Debug tab, choose the Configuration dropdown, choose New Configuration and select the Containers: Attach configuration template Containers: Attach to Node.

1. Configure the debugging port in docker-compose.debug.yml. This is set when you create the file, so you might not need to change it. In the example below, port 9229 is used for debugging on both the host and the container.

   ```yaml
    version: '3.4'

    services:
      node-hello:
        image: node-hello
        build: .
        environment:
          NODE_ENV: development
        ports:
          - 3000
          - 9229:9229
        command: node --inspect=0.0.0.0:9229 ./bin/www
    ```

1. If you have multiple apps, you need to change the port for some of them, so that each app has a unique port. You can point to the right debugging port in the launch.json, and save the file. If you omit this, the port will be chosen automatically.

   Here's an example that shows the Node.js launch configuration - Attach:

   ```json
    "configurations": [
        {
            "type": "node",
            "request": "attach",
            "name": "Containers: Attach to Node",
            "remoteRoot": "/usr/src/app",
            "port": 9229 // Optional; otherwise inferred from the docker-compose.debug.yml.
        },
        // ...
    ]
   ```

1. When done editing the Attach configuration, save launch.json, and select your new launch configuration as the active configuration. In the Debug tab, find the new configuration in the Configuration dropdown.

Screenshot of Configuration dropdown

1. Right-click on the docker-compose.debug.yml file and choose Compose Up.

1. When you attach to a service that exposes an HTTP endpoint that returns HTML, the web browser doesn't open automatically. To open the app in the browser, choose the container in the sidebar, right-click and choose Open in Browser. If multiple ports are configured, you'll be asked to choose the port.

## Node.js (cont. 1)

1. Launch the debugger in the usual way. From the Debug tab, choose the green arrow (Start button) or use kb(workbench.action.debug.start).

## Python

For debugging Python with Docker Compose, follow these steps:

1. On the Debug tab, choose the Configuration dropdown, choose New Configuration, choose Python Debugger, and select the Remote Attach configuration template.

Screenshot of Python Remote Attach

1. You're prompted to choose the host machine (for example, localhost) and port you want to use for debugging. The default debugging port for Python is 5678. If you have multiple apps, you need to change the port for one of them, so that each app has a unique port. You can point to the right debugging port in the launch.json, and save the file. If you omit this, the port will be chosen automatically.

    ```json
         "configurations": [
         {
            "name": "Python Debugger: Remote Attach",
            "type": "debugpy",
            "request": "attach",
            "port": 5678,
            "host": "localhost",
            "pathMappings": [
                {
                    "localRoot": "${workspaceFolder}",
                    "remoteRoot": "/app"
                }
            ]
        }
         ]
    ```

1. When done editing the Attach configuration, save the launch.json. Navigate to the Debug tab, and select Python Debugger: Remote Attach as the active configuration.

1. If you already have a valid Dockerfile, we recommend running the command Containers: Add Docker Compose Files to Workspace. This will create a docker-compose.yml file and also a docker-compose.debug.yml, which volume maps and starts the Python debugger in the container. If you do not have a Dockerfile already, we recommend running Containers: Add Docker Files to Workspace and selecting Yes to include Docker Compose files.
