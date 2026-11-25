---
title: "Chat participants (deprecated)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/chat.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Chat participants (deprecated)."
relates_to:
---

# Chat participants (deprecated)

> Source: https://code.visualstudio.com/api/extension-guides/ai/chat.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Chat participants (deprecated).

Chat participants are deprecated and are not supported in the Copilot harness. The Chat Participant API remains available for Local harness compatibility. Do not use it for new Copilot integrations.

For an existing participant, follow [Replace chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). The guide covers migration for both people who use a participant and extension authors who maintain one.

## Choose a replacement

Start with an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) that packages skills and an MCP server:

* Skills provide domain knowledge and reusable workflows that users can invoke as slash commands.
* MCP tools retrieve data and perform actions.
* MCP Apps provide interactive controls, including buttons, forms, and multi-step workflows. See the [MCP integration reference](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md).
* Custom agents optionally provide an ongoing specialist role.

Use [extension tools](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) when the integration needs live editor context or access to VS Code APIs. For information the user can supply directly, use [chat context attachments](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

There is no automatic conversion of a participant's request handler, history, feedback events, or response UI. Rebuild interactive UI as an MCP App where appropriate; app-level confirmation does not replace host tool approvals. Keep bespoke model orchestration or editor UI in extension commands and views when it does not fit a tool-based workflow.

## Related resources

* [Migrate a code tutor to a plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md)
* [Build editor features with the Language Model API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model.md)
