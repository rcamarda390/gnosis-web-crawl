---
title: "Developing with Remote Tunnels: Can I configure policies across my organization?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/tunnels.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Developing with Remote Tunnels: Can I configure policies across my organization?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels-3.md
---

# Developing with Remote Tunnels

> Source: https://code.visualstudio.com/docs/remote/tunnels.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Developing with Remote Tunnels: Can I configure policies across my organization?.

## Can I configure policies across my organization?

If you're part of an organization that wants to control access to port forwarding, you can do so by allowing or denying access to the domain global.rel.tunnels.api.visualstudio.com.

For users running Windows devices, you can also configure and then deploy group policy settings for dev tunnels. You can learn more in the [dev tunnels documentation](https://learn.microsoft.com/azure/developer/dev-tunnels/policies).

## How can I ensure I keep my tunnel running?

You have a few options:

* Use the service command to run as a service. You can run code tunnel service install and code tunnel service uninstall to install and remove them.
* Use the no-sleep option, code tunnel --no-sleep, to prevent your remote machine from going to sleep.

As mentioned in the [code CLI doc](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md), you can explore all the possible CLI commands and options through code tunnel --help.

## Can I use other Remote Development Extensions or a dev container while I'm tunneling?

Yes! Currently, you can connect to [WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md) and [dev containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) over Remote - Tunnels.
