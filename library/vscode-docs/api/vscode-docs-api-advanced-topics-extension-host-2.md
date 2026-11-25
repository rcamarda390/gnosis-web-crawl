---
title: "Extension Host: Preferred extension location (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/extension-host.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Extension Host: Preferred extension location (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-extension-host.md
---

# Extension Host

> Source: https://code.visualstudio.com/api/advanced-topics/extension-host.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Extension Host: Preferred extension location (cont. 2).

## Preferred extension location (cont. 2)

Note: Prior VS Code releases (<1.40) allowed an extension to specify a single location as a string but this is deprecated in favor of multiple locations as an array.

If an extension can run on Node.js and in the browser, a Node.js extension host will be selected if available. There's one exception, when the configuration is VS Code for the Web with Codespaces and the extensionKind is set to ui, then the web extension host is preferred over the remote extension host.

If an extension is web-only, it will always run on the web extension host, regardless of the extensionKind setting. We recommend to not define extensionKind in that case.

## Stability and Performance

VS Code aims to deliver a stable and high performance editor to users, and misbehaving extensions should not impact the user experience. The Extension Host in VS Code prevents extensions from:

* Impacting startup performance
* Slowing down UI operations
* Modifying the UI

Additionally, VS Code lets extensions declare their [Activation Events](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) and loads them lazily. For example, the Markdown extension should only be loaded when a user opens a Markdown file. This makes sure that extensions do not consume unnecessary CPU and memory.
