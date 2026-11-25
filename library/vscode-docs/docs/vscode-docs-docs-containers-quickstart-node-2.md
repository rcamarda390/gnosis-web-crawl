---
title: "Node.js in a container: Debug in the service container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/quickstart-node.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Node.js in a container: Debug in the service container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node.md
---

# Node.js in a container

> Source: https://code.visualstudio.com/docs/containers/quickstart-node.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Node.js in a container: Debug in the service container.

## Debug in the service container

When the Container Tools extension adds files to the application, it also adds a VS Code debugger configuration in .vscode/launch.json for debugging the service when running inside a container. The extension detects the protocol and port used by the service and points the browser to the service.

1. Set a breakpoint in the get() handler for the '/' route in routes/index.js.

1. Make sure the Containers: Node.js Launch debugger configuration is selected.

Selected debug configuration

1. Start debugging (use the kb(workbench.action.debug.start) key).
    - The image for the service builds.
    - The container for the service runs.
    - The browser opens to the (random) port mapped to the service container.
    - The debugger stops at the breakpoint in index.js.

    > Note that, because the debugger attaches *after* the application starts, the breakpoint may be missed the first time around; you might have to refresh the browser to see the debugger break on the second try.
    >
    > You can configure the application to wait for the debugger to attach before starting execution by setting the [inspectMode](by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md) property to break in the docker-run: debug task in tasks.json under the node object.

## View the application logs

You can view the logs in VS Code by using the View Logs command on the container:

1. Navigate to the Container Explorer.
1. In the Containers view, right-click on your container and choose View Logs.

Screenshot of logs in the terminal

1. The output will be displayed in the terminal.

## Next steps

You're done! Now that your container is ready, you may want to:

- [Learn about debugging Node.js in a container](https://code.visualstudio.com/docs/containers/debug-node.md)
- [Customize your Docker build and run tasks](by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md)
- [Push your image to a container registry](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-container-registries.md)
- [Learn about using Docker Compose](by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md)
