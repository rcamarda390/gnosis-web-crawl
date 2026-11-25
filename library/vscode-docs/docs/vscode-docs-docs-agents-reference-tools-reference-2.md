---
title: "Tools and context reference: Context items"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/tools-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tools and context reference: Context items."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-tools-reference.md
---

# Tools and context reference

> Source: https://code.visualstudio.com/docs/agents/reference/tools-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tools and context reference: Context items.

## Context items

Type # followed by a file, folder, or symbol name, then select the item from the picker. The placeholders below represent the name of the item you want to attach.

| Reference | Context supplied |
|---|---|
| #<file> | A file selected from the context picker. |
| #<folder> | A folder selected from the context picker. |
| #<symbol> | A code symbol. Open the file containing the symbol first. |
| #selection | The current editor selection, available when text is selected. |

Use Add Context or drag items into chat to attach other context, such as images, errors, or GitHub issues. See [Add context to chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) for supported sources and attachment methods.

## Related resources

* [Understand tools in the agent loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-tools.md).
* [Migrate existing customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).
