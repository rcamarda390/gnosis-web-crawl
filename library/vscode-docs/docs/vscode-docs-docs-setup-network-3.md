---
title: "Network connections in Visual Studio Code: Legacy proxy server support"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/network.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Network connections in Visual Studio Code: Legacy proxy server support."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-network-2.md
---

# Network connections in Visual Studio Code

> Source: https://code.visualstudio.com/docs/setup/network.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network connections in Visual Studio Code: Legacy proxy server support.

## Legacy proxy server support

Extensions don't benefit yet from the same proxy support that VS Code supports. You can follow this issue's development in [GitHub](https://github.com/microsoft/vscode/issues/12588).

Similarly to extensions, a few other VS Code features don't yet fully support proxy networking, namely the CLI interface. The CLI interface is what you get when running code --install-extension vscodevim.vim from a command prompt or terminal. You can follow this issue's development in [GitHub](https://github.com/microsoft/vscode/issues/29910).

Due to both of these constraints, the setting(http.proxy), setting(http.proxyStrictSSL) and setting(http.proxyAuthorization) variables are still part of VS Code's settings, yet they are only respected in these two scenarios.

## Troubleshooting

For a managed-device incident, start with [administrator troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md) to distinguish policy restrictions from account, version, and network failures before changing the configuration.

Here are some helpful links that might help you troubleshoot networking issues in VS Code:

* [Network Settings](https://www.chromium.org/developers/design-documents/network-settings)
* [Debugging problems with the network proxy](https://www.chromium.org/developers/design-documents/network-stack/debugging-net-proxy)
* [Configuring a SOCKS proxy server in Chrome](https://www.chromium.org/developers/design-documents/network-stack/socks-proxy)
* [Proxy settings and fallback (Windows)](https://www.chromium.org/developers/design-documents/network-stack/proxy-settings-fallback)
