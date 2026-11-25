---
title: "Dev Containers FAQ: How can I build or deploy container images into my local Docker / Kubernetes install when working in"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Dev Containers FAQ: How can I build or deploy container images into my local Docker / Kubernetes install when working in."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-faq-3.md
---

# Dev Containers FAQ

> Source: https://code.visualstudio.com/docs/devcontainers/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dev Containers FAQ: How can I build or deploy container images into my local Docker / Kubernetes install when working in.

## How can I build or deploy container images into my local Docker / Kubernetes install when working inside a container?

You can build images and deploy containers by forwarding the Docker socket and installing the Docker CLI (and kubectl for Kubernetes) in the container. See the [Docker outside of Docker](https://github.com/devcontainers/templates/tree/main/src/docker-outside-of-docker), [Docker outside of Docker Compose](https://github.com/devcontainers/templates/tree/main/src/docker-outside-of-docker-compose), and [Kubernetes-Helm](https://github.com/devcontainers/templates/tree/main/src/kubernetes-helm) dev container definitions for details.

## What are the connectivity requirements for the VS Code Server when it is running in a container?

Installation of VS Code Server requires that your local machine have outbound HTTPS (port 443) connectivity to:

- update.code.visualstudio.com
- vscode.download.prss.microsoft.com

The Dev Containers extensions will download VS Code Server locally and copy it to the container once connected.

You can install extensions manually without an internet connection using the Extensions: Install from VSIX... command, but if you use the extension panel or devcontainer.json to install extensions, your local machine and VS Code Server will need outbound HTTPS (port 443) access  to:

- marketplace.visualstudio.com
- *.gallerycdn.vsassets.io (Azure CDN)

Finally, some extensions (like C#) download secondary dependencies from download.microsoft.com or download.visualstudio.microsoft.com. Others (like [Visual Studio Live Share](https://learn.microsoft.com/visualstudio/liveshare/reference/connectivity#requirements-for-connection-modes)) may have additional connectivity requirements. Consult the extension's documentation for details if you run into trouble.

VS Code Server runs on a random port inside the container and VS Code itself uses docker exec to communicate with it over Docker's configured communication channel.

## As an extension author, what do I need to do to make sure my extension works?

The VS Code extension API hides most of the implementation details of running remotely so many extensions will just work inside dev containers without any modification. However, we recommend that you test your extension in a dev container to be sure that all of its functionality works as expected. See the article on [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## What other resources are there that may be able to answer my question?

The following articles may help answer your question:

* [Advanced container configuration](https://code.visualstudio.com/remote/advancedcontainers/overview.md) or [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md)
* [Dockerfile reference](https://docs.docker.com/engine/reference/builder/)
* [Docker Compose file reference](https://docs.docker.com/compose/compose-file/)
* [Docker Desktop for Windows troubleshooting guide](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/) and [FAQ](https://docs.docker.com/desktop/troubleshoot-and-support/faqs/windowsfaqs/)
* [Docker Desktop for Mac troubleshooting guide](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/) and [FAQ](https://docs.docker.com/desktop/troubleshoot-and-support/faqs/macfaqs/)
