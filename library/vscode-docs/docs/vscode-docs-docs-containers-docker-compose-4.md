---
title: "Use Docker Compose: Python (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/docker-compose.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Docker Compose: Python (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-5.md
---

# Use Docker Compose

> Source: https://code.visualstudio.com/docs/containers/docker-compose.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Docker Compose: Python (cont. 1).

## Python (cont. 1)

    > Note: By default, when using Containers: Add Docker Files to Workspace, choosing the Django and Flask options will scaffold a Dockerfile configured for Gunicorn. Follow the instructions in the [Python in a container quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md) to ensure it is configured properly before proceeding.

1. Right-click on the docker-compose.debug.yml file (example shown below) and choose Compose Up.

    ```yaml
    version: '3.4'

    services:
      pythonsamplevscodedjangotutorial:
        image: pythonsamplevscodedjangotutorial
        build:
          context: .
          dockerfile: ./Dockerfile
        command: ["sh", "-c", "pip install debugpy -t /tmp && python /tmp/debugpy --wait-for-client --listen 0.0.0.0:5678 manage.py runserver 0.0.0.0:8000 --nothreading --noreload"]
        ports:
          - 8000:8000
          - 5678:5678
    ```

1. Once your container is built and running, attach the debugger by hitting kb(workbench.action.debug.start) with the Python Debugger: Remote Attach launch configuration selected.

Screenshot of debugging in Python

    > Note: If you would like to import the Python debugger into a specific file, more information can be found in the [debugpy README](https://github.com/microsoft/debugpy#debugpy-import-usage).

1. When you attach to a service that exposes an HTTP endpoint and returns HTML, the web browser may not open automatically. To open the app in the browser, right-click the container in the Container Explorer and choose Open in Browser. If multiple ports are configured, you'll be asked to choose the port.

Screenshot - Open in Browser

    You're now debugging your running app in the container.

## .NET

1. On the Debug tab, choose the Configuration dropdown, choose New Configuration and select the Container Attach configuration template Containers: .NET Attach (Preview).

1. VS Code tries to copy vsdbg from the host machine to the target container using a default path. You can also provide a path to an existing instance of vsdbg in the Attach configuration.

   ```json
    "netCore": {
        "debuggerPath": "/remote_debugger/vsdbg"
    }
   ```

1. When done editing the Attach configuration, save launch.json, and select your new launch configuration as the active configuration. In the Debug tab, find the new configuration in the Configuration dropdown.

1. Right-click on the docker-compose.debug.yml file and choose Compose Up.

1. When you attach to a service that exposes an HTTP endpoint that returns HTML, the web browser doesn't open automatically. To open the app in the browser, choose the container in the sidebar, right-click and choose Open in Browser. If multiple ports are configured, you'll be asked to choose the port.

1. Launch the debugger in the usual way. From the Debug tab, choose the green arrow (Start button) or use kb(workbench.action.debug.start).

Screenshot of starting debugging

1. If you try to attach to a .NET app running in a container, you'll see a prompt ask to select your app's container.

Screenshot of container selection

   To skip this step, specify the container name in the Attach configuration in launch.json:

   ```json
       "containerName": "Your ContainerName"
   ```

   Next, you're asked if you want to copy the debugger (vsdbg) into the container. Choose Yes.

Screenshot of debugger prompt

If everything is configured correctly, the debugger should be attached to your .NET app.

Screenshot of debug session

## Volume mounts

By default, the Container Tools extension does not do any volume mounting for debugging components. There's no need for it in .NET or Node.js, since the required components are built into the runtime. If your app requires volume mounts, specify them by using the volumes tag in the docker-compose*.yml files.

```yaml
volumes:
    - /host-folder-path:/container-folder-path
```
