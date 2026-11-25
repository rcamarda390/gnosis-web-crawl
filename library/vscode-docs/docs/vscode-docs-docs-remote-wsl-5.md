---
title: "Developing in WSL: What are the connectivity requirements for the WSL extension?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing in WSL: What are the connectivity requirements for the WSL extension?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-6.md
---

# Developing in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing in WSL: What are the connectivity requirements for the WSL extension?.

## What are the connectivity requirements for the WSL extension?

The WSL extension and VS Code Server require outbound HTTPS (port 443) connectivity to:

- update.code.visualstudio.com
- vscode.download.prss.microsoft.com
- marketplace.visualstudio.com
- *.gallerycdn.vsassets.io (Azure CDN)

Some extensions (like C#) download secondary dependencies from download.microsoft.com or download.visualstudio.microsoft.com. Others (like [Visual Studio Live Share](https://learn.microsoft.com/visualstudio/liveshare/reference/connectivity#requirements-for-connection-modes)) may have additional connectivity requirements. Consult the extension's documentation for details if you run into trouble.

All other communication between the server and the VS Code client is accomplished through a random local TCP port. You can find a list of locations VS Code itself needs access to in the [network connections article](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md).

## I'm behind a proxy and have connectivity issues

Proxy settings might be missing on either the Windows or the WSL side.

When a remote window is opened out of VSCode, the WSL extension tries to download the VSCode server on the Windows side. It therefore uses the Window side proxy configuration:

- inherited from the OS settings
- as described in [Network Connections in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md)

When the remote VSCode is started from a WSL terminal, the download is done using wget in the WSL distro. Proxy settings can be configured in:

- wget proxy settings: [https://stackoverflow.com/questions/11211705/how-to-set-proxy-for-wget](https://stackoverflow.com/questions/11211705/how-to-set-proxy-for-wget)
- manually in the [server setup script](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md)

Once the server is up and running the proxy settings on the *Remote* tab are used.

## Extensions fail to connect to the internet when installed remotely

Remote extensions can fail to connect if they use a local proxy configuration that is not valid in the remote environment.

Resolution: Configure the remote environment to use its own proxy settings:

1. While connected to the remote environment, open Settings and select the Remote tab.
2. Disable Http: Use Local Proxy Configuration (http.useLocalProxyConfiguration).
3. Ensure that the remote environment has internet access. If it requires a proxy, configure Http: Proxy (http.proxy) in the Remote settings, or set HTTP_PROXY or HTTPS_PROXY in the environment used to start the remote server.

If you change environment variables, restart the remote server so that it picks up the changes.

## Can I force an extension to run locally / remotely ?

Extensions are typically designed and tested to either run locally or remotely, not both. However, if an extension supports it, you can force it to run in a particular location in your settings.json file.

For example, the setting below will force the [Container Tools](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) extension to run locally and [Remote - SSH: Editing Configuration Files](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh-edit) extension to run remotely instead of their defaults:

```json
"remote.extensionKind": {
    "ms-azuretools.vscode-containers": [ "ui" ],
    "ms-vscode-remote.remote-ssh-edit": [ "workspace" ]
}
```

A value of "ui" instead of "workspace" will force the extension to run on the local UI/client side instead. Typically, this should only be used for testing unless otherwise noted in the extension's documentation since it can break extensions. See the article on [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.
