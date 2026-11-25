---
title: "Code-tutor chat participant tutorial (deprecated)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/chat-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Code-tutor chat participant tutorial (deprecated)."
relates_to:
---

# Code-tutor chat participant tutorial (deprecated)

> Source: https://code.visualstudio.com/api/extension-guides/ai/chat-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code-tutor chat participant tutorial (deprecated).

Chat participants are deprecated and are not supported in the Copilot harness. This tutorial has been retired. The Chat Participant API remains available for Local harness compatibility.

For the supported approach, follow [Migrate a code tutor to a plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Package teaching workflows as skills and exercise operations as MCP tools. Use MCP Apps for interactive exercises, and extension tools when you need live editor context.

The migration guide explains which participant responsibilities have replacements and which require redesign. Renaming a participant or copying its request handler into a custom-agent file does not migrate the integration.

## Related resources

* [Package an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md)
* [Integrate MCP tools and Apps](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md)
* [Build editor annotations with the Language Model API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-tutorial.md)
