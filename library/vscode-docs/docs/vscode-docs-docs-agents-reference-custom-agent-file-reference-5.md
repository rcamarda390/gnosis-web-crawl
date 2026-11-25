---
title: "Custom agent file reference: Copilot-specific configuration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference: Copilot-specific configuration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-6.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference: Copilot-specific configuration.

## Copilot-specific configuration

The editor provides nested completions, hovers, and structural validation for these Copilot fields:

* github: a toolsets array and a permissions map. GitHub MCP toolsets aren't Local user-defined tool-set files.
* mcp-servers: a map of server definitions, with local command-based or remote URL-based configurations. The editor checks property types, tool arrays, URLs, and positive timeouts.
* hooks: event maps with action arrays. Validation checks event-specific action combinations, matcher patterns, URLs, and positive timeouts. Use the [agent-scoped hook reference](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) for runtime requirements.

Structural validation doesn't start or authenticate MCP servers, or prove that a hook executes.

> [!IMPORTANT]
> Editor schema support doesn't guarantee runtime support. When converting agent files to SDK custom-agent configuration, including plugin-provided agents, VS Code doesn't forward model-policy, mcp-servers, github, deferred-tool-loading, strict-tools-list, or include-custom-instructions. VS Code enforces model-policy for the agent selected in chat, but this isn't a runtime-wide model restriction. Don't rely on the other fields to configure the runtime behavior of converted agents. To make MCP tools available to a session, use the [supported MCP server configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).

## Subagent configuration

In Local, restrict a coordinator to named workers by combining agents with the agent tool set:

```yaml
tools: ['agent']
agents: ['Researcher', 'Implementer']
```

Agent names are case-sensitive. Explicitly listing an agent in agents permits invocation even if that worker sets disable-model-invocation: true. To allow a subagent to delegate further, enable setting(chat.subagents.allowInvocationsFromSubagents). This also applies to an agent that lists itself. See [Nested subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

These coordinator controls are Local-only. For the Copilot workflow, see [Create and invoke a reusable subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

## Visibility and invocation

To hide an agent from the picker while keeping it available for delegation:

```yaml
user-invocable: false
disable-model-invocation: false
```

These fields change the shared agent definition, not a personal visibility preference. See [Customize the agents dropdown list](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

## Handoff fields

Each object in the handoffs array defines a transition in the Local harness feature(local-harness):

| Field | Type | Description |
|-------|------|-------------|
| label | String, required | Text on the handoff button. |
| agent | String, required | The target agent identifier. |
| prompt | String, required | The prompt to pre-fill when the user selects the handoff. |
| send | Boolean | Whether to submit the prompt automatically. Defaults to false. |
| model | String | Model to select for the handoff. Use the qualified name in the format <model name> (<vendor>), such as <model name> (copilot). |

```yaml
handoffs:
  - label: Implement Plan
    agent: agent
    prompt: Implement the plan outlined above.
    send: false
    model: <model name> (copilot)
```

Replace the model placeholder with an available model, or omit model. For a planning-to-implementation walkthrough, see [Handoffs](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).
