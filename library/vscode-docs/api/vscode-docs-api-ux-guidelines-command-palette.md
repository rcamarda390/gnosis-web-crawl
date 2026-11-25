---
title: "Command Palette"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/ux-guidelines/command-palette.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Command Palette."
relates_to:
---

# Command Palette

> Source: https://code.visualstudio.com/api/ux-guidelines/command-palette.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Command Palette.

The [Command Palette](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) is where all Commands are found. It's important that your command names are labeled appropriately so users can easily find them.

✔️ Do

* Add keyboard shortcuts where appropriate
* Use clear names for commands
* Group commands together in the same category

❌ Don't

* Overwrite existing keyboard shortcuts
* Use emojis in command names

Command Palette

*This example features commands each displaying a clear category prefix, for example "GitHub Issues".*

## Links

* [Commands API reference](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md)
* [Commands extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md)
* [Hello World extension sample](https://github.com/microsoft/vscode-extension-samples/tree/main/helloworld-sample)
