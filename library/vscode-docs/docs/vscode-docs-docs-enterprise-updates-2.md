---
title: "Manage updates in enterprise environments: Network requirements"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/updates.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage updates in enterprise environments: Network requirements."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md
---

# Manage updates in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/updates.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage updates in enterprise environments: Network requirements.

## Network requirements

The built-in updater checks for and downloads updates from Microsoft services. If your network has restricted access, account for both the update service and download CDN:

* update.code.visualstudio.com - VS Code download and update server
* vscode.download.prss.microsoft.com - VS Code download CDN

See the [network documentation](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) for other service hostnames. Linux repository and Snap downloads use their respective package-distribution services.

## Related resources

* [Enterprise policies reference](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) - Complete list of enterprise policies
* [Network connections](by-subject/vscode-docs/docs/vscode-docs-docs-setup-network.md) - Proxy and firewall configuration
