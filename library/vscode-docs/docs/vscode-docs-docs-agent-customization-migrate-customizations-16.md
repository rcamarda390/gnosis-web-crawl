---
title: "Migrate customizations to the Copilot harness in VS Code: If you use a participant"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: If you use a participant."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-15.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-17.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: If you use a participant.

## If you use a participant

For built-in participant workflows, ask the Copilot agent directly. For example, replace @vscode how do I enable word wrapping with How do I turn on word wrapping in the editor?. For codebase or terminal questions, attach the relevant files, terminal output, or other [context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

For an extension-provided participant, check whether its publisher provides an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), MCP server, or extension tools. Install the replacement and follow its setup instructions. Removing the @name prefix does not give Copilot access to the participant's private data, services, or implementation.

There is no automatic conversion of an installed participant. If its publisher has not provided a replacement, ask for one. Keep Local compatibility only while you still need the original integration.

## If you maintain a participant

This section is for extension publishers replacing a participant implementation. If you only use an installed participant, follow the user guidance instead.

Start with an agent plugin containing skills and an MCP server. Skills describe the domain workflow, and MCP tools provide the data and actions needed to complete it. Add a custom agent when users need an ongoing specialist role. This separates reusable expertise from the code that accesses a service and makes the integration usable beyond one editor.

Choose based on the interaction, not the participant as a whole:

* [MCP elicitation](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md): use when a tool needs input and standard host controls are sufficient. Supply a question and schema without building a frontend, for example to select exercise difficulty.
* [MCP Apps](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md): use when the interaction needs your own layout, controls, or visualization. Implement a frontend, for example an interactive exercise that accepts answers and shows feedback.

An integration can use both. Prefer [extension tools](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) when the integration needs editor APIs or live editor context that an independent MCP server cannot access.

Inventory the responsibilities of your participant before choosing its components:

## If you maintain a participant (cont. 1)

| Participant responsibility | Migration approach | What to review |
|----------------------------|--------------------|----------------|
| Domain instructions and examples | Put task-specific knowledge in a skill. Use a custom agent for a persistent role, or instruction files for standing project guidance. | Move the useful instructions, not the entire request-handler implementation. |
| Slash commands such as @tutor /exercise | Create explicitly invoked skills for the workflows. Set disable-model-invocation: true when they should run only on request. | Choose the skill name and argument guidance. Plugin skills use the plugin's command prefix, not the old @participant syntax. |
| Service access, retrieval, or actions | Expose bounded operations as MCP tools and include the server configuration in the plugin. | Preserve authentication, input validation, cancellation, error reporting, and approval requirements. Do not put secrets in the plugin. |
| Missing information or a structured choice during a tool call | Use MCP elicitation to collect input through host-rendered controls. | Requests require an active turn and are canceled in Autopilot. Handle declined or canceled input without continuing the action that needs it. Keep credentials out of forms. |
| Custom forms, visualizations, or interactive exercise UI | Return an MCP App from a tool and implement the interaction in its UI. | This requires a new UI implementation, not a conversion of ChatResponseStream calls. |
| Selection, diagnostics, or other editor state | Let users attach context, or expose editor-specific operations through extension tools. | An MCP server does not automatically have access to VS Code APIs. Extension tools require the contributing extension and a connected editor. |
