---
title: "Network connections in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/network.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Network connections in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-network-2.md
---

# Network connections in Visual Studio Code

> Source: https://code.visualstudio.com/docs/setup/network.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Network connections in Visual Studio Code.

Visual Studio Code is built on top of [Electron](https://www.electronjs.org) and benefits from all the networking stack capabilities of [Chromium](https://www.chromium.org/). This also means that VS Code users get much of the networking support available in [Google Chrome](https://www.google.com/chrome/index.html).

## Plan network access for managed devices

As part of a [managed deployment](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md), identify which services the installation and developer accounts need. Coordinate firewall, proxy, and certificate changes with your network team.

* Installation and servicing: Review the [application update service and download CDN](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md). If you use Linux repositories or Snap, also review the package-distribution requirements in the [Linux installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md).
* Extension distribution: Decide whether clients use the public Marketplace or a [private marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-extensions.md).
* AI services: Check connectivity for the affected account and client with the [AI network diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).

Use the hostnames below for the services in scope rather than treating every endpoint as a requirement for every deployment.

## Common hostnames

A handful of features within VS Code require network communication to work, such as the auto-update mechanism, querying and installing extensions, and telemetry. For these features to work properly in a proxy environment, you must have the product correctly configured.

If you are behind a firewall that needs to allow specific domains used by VS Code, here's the list of hostnames you should allow communication to go through:

* update.code.visualstudio.com - Visual Studio Code download and update server
* code.visualstudio.com - Visual Studio Code documentation
* go.microsoft.com - Microsoft link forwarding service
* marketplace.visualstudio.com - Visual Studio Marketplace
* *.gallery.vsassets.io - Visual Studio Marketplace
* *.gallerycdn.vsassets.io - Visual Studio Marketplace
* rink.hockeyapp.net - Crash reporting service
* raw.githubusercontent.com - GitHub repository raw file access
* vsmarketplacebadges.dev - Visual Studio Marketplace badge service
* *.vscode-cdn.net - Visual Studio Code CDN
* vscode.download.prss.microsoft.com - Visual Studio Code download CDN
* download.visualstudio.microsoft.com - Visual Studio download server, provides dependencies for some VS Code extensions (C++, C#)
* vscode-sync.trafficmanager.net - Visual Studio Code Settings Sync service
* vscode-sync-insiders.trafficmanager.net - Visual Studio Code Settings Sync service (Insiders)
* vscode.dev - Used as a fallback when logging in with GitHub or Microsoft for an extension or Settings Sync (just vscode.dev/redirect)
* *.vscode-unpkg.net - Used when loading web extensions
* default.exp-tas.com - Visual Studio Code Experiment Service, used to provide experimental user experiences
