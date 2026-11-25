---
title: "Container Tools Tips and Tricks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Container Tools Tips and Tricks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting-2.md
---

# Container Tools Tips and Tricks

> Source: https://code.visualstudio.com/docs/containers/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Container Tools Tips and Tricks.

This article covers troubleshooting tips and tricks for the Visual Studio Code [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) extension. See the [Overview](by-subject/vscode-docs/docs/vscode-docs-docs-containers-overview.md) and quickstart articles for [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-node.md), [Python](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-python.md), or [ASP.NET](by-subject/vscode-docs/docs/vscode-docs-docs-containers-quickstart-aspnet-core.md) for details on setting up and working with containers.

## Running as a non-root user

For security reasons, we recommend selecting the default ports when executing the Containers: Add Docker Files to Workspace... command, or otherwise opting for a port greater than 1023 whenever possible. This will allow VS Code to configure the Dockerfile with non-root access and prevent a malicious user from elevating permissions in the container. In some cases, there is no port selection, so the Container Tools extension configures non-root access by default. In all cases, you must ensure each resource (such as ports and files) modified or used by your application can be accessed by a non-root user in your container.

If you select a port less than 1024 when adding Dockerfiles to the workspace, the Container Tools extension cannot create a Dockerfile that runs the container as a non-root user. This is because ports in this range are called well-known or system ports and must execute with root privileges in order to bind a network socket to an IP address.

The Containers: Add Docker Files to Workspace... command sets up non-root privileges if you choose a non-system port. If your current Dockerfile and tasks.json is not set up for non-root usage, try running the command Containers: Add Docker Files to Workspace..., and select a port greater than 1023. This command overwrites your current Dockerfile and tasks.json. For some project types, such as Python: General, you might still need to modify your Dockerfile and tasks.json. Within the Dockerfile, you must expose a non-system port, create a working directory for your app code, and then add a non-root user with access to the app directory. Ensure that your exposed port is updated wherever it is referenced. In the example below, the Gunicorn port had to be updated to match the exposed port:

## Running as a non-root user (cont. 1)

```docker
# 1024 or higher
EXPOSE 1024

# ... other directives such as installing requirements.txt file

# Creates /app in container if it does not already exist
# Ports code into /app
WORKDIR /app
ADD . /app

# Creates a non-root user and adds permission to access the /app folder
RUN adduser -u 5678 --disabled-password --gecos "" appuser && chown -R appuser /app
USER appuser

CMD ["gunicorn", "--bind", "0.0.0.0:1024", "pythonPath.to.wsgi"]
```

Next, ensure the docker run task in tasks.json also expects the same port. You can usually search for any occurrences of the old port number in tasks.json and replace it with the new port number.  The following example shows the required changes in the case of a Python Django app:

``` json
{
  "type": "docker-run",
  "label": "docker-run: debug",
  "dependsOn": [
    "docker-build"
  ],
  "python": {
    "args": [
      "runserver",
      "0.0.0.0:1024", //<- Change the number after the colon
      "--nothreading",
      "--noreload"
    ],
    "file": "manage.py"
  }
}
```

## Error "connect EACCES /var/run/docker.sock" on Linux

Since VS Code runs as a non-root user, you will need to follow the steps in "Manage Docker as a non-root user" from [Post-installation steps for Linux](https://aka.ms/AA37yk6) to access Docker from the extension.

## Containers and images have disappeared from Container Explorer

This is most likely caused by a conflict with another extension called Docker Explorer (not authored by Microsoft).  To resolve this issue, use a workaround described [vscode-docker issue #1609](https://github.com/microsoft/vscode-docker/issues/1609#issuecomment-586331394).
