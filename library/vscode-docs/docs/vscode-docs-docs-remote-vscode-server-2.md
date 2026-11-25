---
title: "Visual Studio Code Server: Can I host the VS Code Server as a service?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/vscode-server.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code Server: Can I host the VS Code Server as a service?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-server.md
---

# Visual Studio Code Server

> Source: https://code.visualstudio.com/docs/remote/vscode-server.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code Server: Can I host the VS Code Server as a service?.

## Can I host the VS Code Server as a service?

No, hosting it as a service is not allowed, as specified in the [VS Code Server license](https://aka.ms/vscode-server-license).

## Is there a list of endpoints the VS Code Server uses?

If you're working in a restricted environment, you may need to ensure the VS Code Server has access to the endpoints listed in the following articles:

* [Setup network common hostnames](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md)
* [Connectivity requirements for the VS Code Server](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md)

## Are there any other extension limitations?

Pure UI extensions are not supported when using a web-based instance of VS Code, which you can learn more about in the extension authors [Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) guide.

## Are there browser limitations?

While working in the browser, there are certain limitations and configuration steps to consider. You can read more about this in the [VS Code for the Web](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md) documentation.

## How can I keep the VS Code Server up-to-date?

You will get a notification in VS Code when you connect to your remote machine if an update is available, and you'll be able to update directly through this notification.

## I see an error about keyring storage. What should I do?

Settings Sync requires authentication against a Settings Sync server. The corresponding secret is persisted on the server. This requires to set up a keyring on the server. When the keyring is not set up, the VS Code Server falls back to an in-memory secret stored on the server. In this case, secrets are only persisted during the lifetime of the server.

[This issue](https://github.com/microsoft/vscode-remote-release/issues/8628) provides more context and may help you troubleshoot. If you're still experiencing issues, please feel free to file a new issue in the [VS Code Remote GitHub repo](https://github.com/microsoft/vscode-remote-release/issues).

## Where can I provide feedback or report an issue?

If you have any issues or feedback, please file an issue in the [VS Code Remote GitHub repo](https://github.com/microsoft/vscode-remote-release/issues). When filing an issue, include verbose logging, which you can enable by launching the VS Code Server with the -v flag: code -v tunnel.

You may filter just for VS Code Server issues with the [code-server label](https://github.com/microsoft/vscode-remote-release/issues?q=is%3Aissue+is%3Aopen+label%3Acode-server).
