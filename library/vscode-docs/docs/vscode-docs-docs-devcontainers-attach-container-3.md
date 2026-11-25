---
title: "Attach to a running container: Attach to a container in a Kubernetes cluster"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/attach-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Attach to a running container: Attach to a container in a Kubernetes cluster."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container-2.md
---

# Attach to a running container

> Source: https://code.visualstudio.com/docs/devcontainers/attach-container.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Attach to a running container: Attach to a container in a Kubernetes cluster.

## Attach to a container in a Kubernetes cluster

To attach to a container in a Kubernetes cluster, select Dev Containers: Attach to Running Kubernetes Container... from the Command Palette (kb(workbench.action.showCommands)). Alternatively, first install the [Kubernetes extension](https://marketplace.visualstudio.com/items?itemName=ms-kubernetes-tools.vscode-kubernetes-tools) and kubectl along with the Dev Containers extension. Then select the Kubernetes explorer from the Activity Bar and expand the cluster and Pod where the container you want to attach to resides. Finally, right-click on the container and select Attach Visual Studio Code from the context menu.

> Note: Attached container configuration files are not yet supported for containers in a Kubernetes cluster.

Attach to Kubernetes Container

## Next steps

* [Create a Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) - Create a custom container for your work environment.
* [Advanced Containers](https://code.visualstudio.com/remote/advancedcontainers/overview.md) - Find solutions to advanced container scenarios.
* [devcontainer.json reference](https://containers.dev/implementors/json_reference) - Review the devcontainer.json schema.
