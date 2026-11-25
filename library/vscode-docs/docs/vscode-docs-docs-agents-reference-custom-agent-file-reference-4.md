---
title: "Custom agent file reference: Header fields (cont. 3)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference: Header fields (cont. 3)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-5.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference: Header fields (cont. 3).

## Header fields (cont. 3)

| Field | Type | Description |
|-------|------|-------------|
| hooks | Object | Hook event map scoped to this agent. Supported by Local and Copilot, including plugin-provided agents. See [Agent-scoped hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md). Local execution requires setting(chat.useHooks) and a trusted workspace. |

## Tools

In Copilot, tools supports the built-in aliases execute, read, edit, search, agent, web, and todo. Use * to select all tools.

Use completions to select available client-provided tools with their canonical qualified references, such as browser/<tool>, notebook/<tool>, and vscode/<tool>. Extension tools retain <extensionId>/<tool> references. Don't strip these prefixes or replace them with internal runtime registration names.

To include all tools published by a configured MCP server, use <server name>/*. A namespace's availability depends on the session's MCP inventory. Review [tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) before reusing a tool list in another harness.

In Local, tools can include built-in tools, MCP tools, and tools contributed by extensions. Existing user-defined tool-set references are deprecated and are not supported in Copilot. See [Replace tool sets](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Built-in aliases such as read and search are separate from user-defined tool-set files.

For example, a Local agent can combine built-in tools with an MCP server namespace:

```yaml
tools: ['read', 'search', '<server name>/*']
```

Replace <server name> with the name of a configured MCP server. If tools is omitted in Local, the tools enabled in the tools picker are available. Unavailable tools are ignored.

Local's agent/runSubagent reference isn't a portable delegation tool name. Copilot uses its native task tool for delegation. A qualified client-tool reference such as vscode/toolSearch is valid only when that tool is provided to the Copilot session; the prefix alone doesn't make it Local-only. Review both the tool list and instructions that require a particular tool. For compatibility checks and known editing limitations, see the [tool-discovery migration FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Model preferences

In Local feature(local-harness) and Copilot chat sessions, selecting a custom agent applies the first available model in its model list and its reasoning-effort, if supported by that model.

Use the model identifiers inserted by completions for the intended harness. Copilot completions insert runtime model IDs, including exact provider-qualified IDs for BYOK models. These differ from Local's qualified model display names.

Use model-policy to control whether you can choose a different model:

* preferred (default): You can select any other available model. Your manual choice remains selected for the conversation.
* required: You can select only available models from the agent's list. If none are available, sending is blocked instead of falling back to another model or Auto.

For example, restrict an agent to two models and set its initial thinking effort:

```yaml
model: ['<preferred model ID>', '<fallback model ID>']
model-policy: required
reasoning-effort: high
```

Replace the placeholders with available model identifiers in preference order and choose a supported effort level. You can still change thinking effort in the model picker. The required policy restricts model choices, not effort.

## Skills

In Copilot, use skills to name skills to load into the custom agent's context:

```yaml
skills: ['<skill name>']
```

Replace <skill name> with an enabled skill available to the intended Copilot harness. Completions and hovers show descriptions, sources, and availability details where provided. Disabled or temporarily unavailable skills can also appear, so review their status before selecting them.

This inventory validation is specific to Copilot files. Setting target: vscode uses Local interpretation instead. For skill creation and supported locations, see [Agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md).
