---
title: "Configure agent hooks in Visual Studio Code: Events and payloads"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Events and payloads."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-6.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Events and payloads.

## Events and payloads

Choose an event for the action you need:

| Goal | Copilot event |
|------|---------------|
| Add context when a session starts or resumes | sessionStart |
| Observe a submitted prompt | userPromptSubmitted |
| Inspect or make a decision about a tool call | preToolUse |
| Validate a successful result or add context | postToolUse |
| Save information before compaction | preCompact |
| Observe a subagent starting or finishing | subagentStart, subagentStop |
| Check whether the agent should finish its turn | agentStop |
| Clean up when the session terminates | sessionEnd |

See the [event reference](https://docs.github.com/en/copilot/reference/hooks-reference#hook-event-input-payloads) for the full event list, timing, fields, and subagent coverage. Not all outputs are consumed by every event.

Event names also select the input format. preToolUse receives toolName and toolArgs. The compatible PreToolUse alias receives snake_case fields, but can report Claude-style tool names such as Read, Write, and Edit. Neither format guarantees the same tool arguments as an old Local hook.

## Decisions and failures

For preToolUse, return a documented top-level decision:

```json
{
  "permissionDecision": "deny",
  "permissionDecisionReason": "This operation requires manual review."
}
```

Return {} for no decision. ask requires an interactive approval flow; do not assume it will pause an unattended session for approval. A postToolUse hook can add top-level additionalContext, but cannot undo an action that has already completed.

A hook can also block a submitted prompt before it reaches the model. See Troubleshoot hooks for how blocked prompts, denied tools, and hook failures appear in chat.

Treat error handling as part of the hook contract. GitHub documents command preToolUse errors as denying the tool call, but timeouts as falling through to normal permissions, including for policy hooks. Other events and HTTP hooks have different failure behavior. Test the [exit-code and timeout rules](https://docs.github.com/en/copilot/reference/hooks-reference#exit-codes-for-command-hooks) instead of assuming that every failure blocks work.

## Agent-scoped hooks

An agent-scoped hook is declared in a custom agent's hooks frontmatter and applies while that agent is active. It runs in addition to applicable hooks from other sources.

The [Copilot agent-scoped hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference#agent-scoped-hooks) describes supported command fields, trust requirements, subagent behavior, and exclusions for remote or organization-hosted definitions.

VS Code preserves the hooks field when converting custom agents for Copilot, including plugin-provided agents. Hook mappings remain scoped to their individual agents.

The [custom-agent editor](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) validates hook structure, but selecting an agent or seeing no validation hints doesn't prove that its hooks execute. Verify the expected event and any tool-denial behavior in a trusted session before relying on a hook.

Keep agent-specific automation in the agent's frontmatter. Moving a command to a repository-wide or plugin-wide event changes which agents trigger it and is not an equivalent configuration.
