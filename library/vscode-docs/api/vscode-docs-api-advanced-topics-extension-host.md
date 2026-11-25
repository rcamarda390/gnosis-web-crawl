---
title: "Extension Host"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/extension-host.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Extension Host."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host-2.md
---

# Extension Host

> Source: https://code.visualstudio.com/api/advanced-topics/extension-host.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Extension Host.

The Extension Host is responsible for running extensions.

## Extension Host configurations

Depending on the configuration of VS Code, there are multiple extension hosts running, with different runtimes, at different locations.

* local – A Node.js extension host running locally, on the same machine as the user interface.
* web – A web extension host running in the browser or locally, on the same machine as the user interface.
* remote – A Node.js extension host running remotely in a container or a remote location.

The following table shows which extension hosts are available in the various configurations of VS Code:

| Configuration | local extension host  | web extension host | remote extension host |
--- | --- | --- | ---
| VS Code on the desktop | ✔️ | ✔️ |  |
| [VS Code with remote](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) (Container, SSH, WSL, GitHub Codespace, Tunnel) | ✔️ | ✔️ | ✔️ |
| VS Code for the Web (vscode.dev, github.dev) |  | ✔️ |   |
| VS Code for the Web with Codespaces |  | ✔️ | ✔️ |

## Extension Host runtimes

* Node.js - Extensions are running in a Node.js runtime. Used by the local and remote extension hosts. Extensions need a main entry file to run in it.
* Browser - Extensions are running in [Browser WebWorker](https://developer.mozilla.org/docs/Web/API/Web_Workers_API) runtime. Used by the web extension host. Extensions need a browser entry file to run in it. See the [Web extensions guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md) for more details.

## Preferred extension location

The extension host where an extension is loaded depends on:

* The available extension hosts given by the configuration of VS Code.
* The capabilities of the extension: Can it run in Node.js, and/or the web, or if not indicated, what contributions does it provide?
* Where is the extension installed: On the local machine, on the remote machine, or both.
* The location the extension prefers: the extensionKind property.

extensionKind is a property in the [extension manifest](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md). It allows extensions to specify a preferred running location. That can be the machine that has the workspace (workspace) or the user interface (ui). If an extension can run on both, it can specify an order of preference.

## Preferred extension location (cont. 1)

* "extensionKind": ["workspace"] — Indicates the extension requires access to workspace contents and therefore needs to run where the workspace is located. That can be on the local machine or on the remote machine or Codespace. Most extensions fall into this category.
* "extensionKind": ["ui", "workspace"] — Indicates the extension prefers to run as a UI extension, but does not have any hard requirements on local assets, devices, or capabilities. When using VS Code, the extension will run in VS Code's local extension host if it exists locally and means the user does not have to install the extension on the remote. Otherwise, the extension will run in VS Code's workspace extension host if it exists there. When using VS Code for the Web with Codespaces, it will run in the remote extension host always (as no local extension host is available).
* "extensionKind": ["workspace", "ui"] — Indicates the extension prefers to run as a workspace extension, but does not have any hard requirements on accessing workspace contents. When using VS Code, the extension will run in VS Code's workspace extension host if it exists in remote workspace, otherwise will run in VS Code's local extension host if it exists locally. When using VS Code for the Web with Codespaces it will run in the remote extension host always (as no local extension host is available).
* "extensionKind": ["ui"] — Indicates the extension must run close to the UI because it requires access to local assets, devices, or capabilities or because low latency is required. In the case of VS Code for the Web with Codespaces, where no local extension host is available, such an extension can not load, unless it is also a [web extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-web-extensions.md). It will then be loaded in the web extension host with a limitation that it cannot instantiate a web worker.
