---
title: "Custom agent file reference: Header fields (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference: Header fields (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-4.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference: Header fields (cont. 1).

## Header fields (cont. 1)

| Field | Type | Description |
|-------|------|-------------|
| name | String | The agent's name in the UI. Defaults to the file name. |
| description | String | What the agent does and when to use it. Required by the Copilot schema. |
| argument-hint | String | Hint text that describes the input the agent expects. Shown in the Local chat input. |
| advancedOptions | Object | Local-only map of advanced agent options. Not supported by the Copilot schema. |
| tools | String or array of strings | Tools available to the agent. Tool names and supported aliases depend on the harness. User-defined tool sets are deprecated and are not supported in the Copilot harness. See Tools. |
| agents | Array of strings | Custom agents available as subagents. In Local, use ['*'] or omit the field to allow all available agents, or use [] to prevent subagent use. Include the agent tool set in tools. See Subagent configuration. |
| model | String or array of strings | Preferred model or ordered list of alternatives. Selecting the agent uses the first available model. If omitted, the currently selected model is used. Local subagents also use this field as part of their [model selection order](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md). |
| model-policy | String | Whether the models in model are preferred (default) or required. See Model preferences. |
| reasoning-effort | String | Initial reasoning effort for the selected model, when supported. Supported values depend on the model. Completions use the configured models' advertised capabilities, where available. See [Thinking effort](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md). |
| skills | Array of strings | Names of skills to load into the agent's context in Copilot. Completions and hovers use the matching harness's skill inventory. See Skills. |

## Header fields (cont. 2)

| Field | Type | Description |
|-------|------|-------------|
| deferred-tool-loading | Boolean | Copilot schema field for loading tools on demand. See conversion limits before relying on it. |
| strict-tools-list | Boolean | Copilot schema field for omitting standard required tools that aren't explicitly listed. See conversion limits before relying on it. |
| include-custom-instructions | Boolean | Copilot schema field for including repository custom instructions in the agent's context. See conversion limits before relying on it. |
| github | Object | GitHub MCP configuration recognized by the Copilot schema, with toolsets and permissions properties. See Copilot-specific configuration. |
| user-invocable | Boolean | Whether the agent appears in the agents dropdown in Local and Copilot. Defaults to true. Set to false to hide a subagent-only helper from the picker. |
| disable-model-invocation | Boolean | Whether to prevent other agents from invoking this agent as a subagent. Defaults to false. See Subagent configuration for the Local explicit-list exception. |
| infer | Boolean | Deprecated. Use user-invocable and disable-model-invocation to control picker visibility and subagent invocation separately. |
| target | String | Override the harness used to interpret the file in the editor: vscode for Local or github-copilot for Copilot. Omit it to follow the selected harness. This doesn't switch the session's harness. |
| mcp-servers | Object or null | Agent-scoped MCP server definitions recognized by Copilot file editing. See Copilot-specific configuration for schema support and conversion limits. |
| handoffs | Array of objects | Suggested transitions to another agent after a response in Local. See Handoff fields. |
