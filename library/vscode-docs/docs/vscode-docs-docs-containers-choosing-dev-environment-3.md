---
title: "Your development environment: Debugging in a container"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/choosing-dev-environment.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Your development environment: Debugging in a container."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-choosing-dev-environment.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-choosing-dev-environment-2.md
---

# Your development environment

> Source: https://code.visualstudio.com/docs/containers/choosing-dev-environment.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Your development environment: Debugging in a container.

## Debugging in a container

The Container Tools extension supports debugging .NET and Node.js-based services running inside a container. Other programming languages are not supported at this time.

Debugging in a container may be harder to set up than regular debugging because a container is a stronger isolation mechanism than a process. In particular:

- The debug engine running inside VS Code process needs to communicate with the service process being debugged. In the case of a service running inside a container, this implies network communication via a common network (typically Docker host network). The container needs to have appropriate ports exposed via the Docker host network for the debug engine to connect to the service process (Node.js), or debugger proxy running inside the container (.NET).
- Source file information generated during build time is valid in the context of the build environment (where VS Code is running). The container filesystem is different from the build environment filesystem, and paths to source files need to be re-mapped in order for the debugger to display correct source file when a breakpoint is hit.

Because of the concerns above, it is generally recommended to use regular debugging, and employ debugging in a container when necessary.

For more information about how to set up debugging inside a container see [ASP.NET Core quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md), [Node.js quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node.md), and [Container Tools extension task properties](by-subject/vscode-docs/docs/vscode-docs-docs-containers-reference.md) (docker-build and docker-run tasks).

## Next steps

Read on to learn more about

- [Build and run a Node.js app in a container](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node.md)
- [Build and run an ASP.NET Core app in a container](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md)
