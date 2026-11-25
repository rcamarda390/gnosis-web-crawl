---
title: "Use subagents in Visual Studio Code: Invoke a Local subagent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/subagents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use subagents in Visual Studio Code: Invoke a Local subagent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-4.md
---

# Use subagents in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/run/subagents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use subagents in Visual Studio Code: Invoke a Local subagent.

## Invoke a Local subagent

In the Chat view, select the Local harness and Agent role. Open Configure Tools and select Run Subagent (agent/runSubagent). Then request a focused task in your prompt. See [Local tool selection](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

Local subagents receive the delegated task and applicable instructions, not the main conversation history. Each invocation is stateless: follow-up work requires a new invocation with the relevant context.

For a reusable Local prompt file or coordinator, include the agent tool set in tools. Local's agents frontmatter can restrict the coordinator to named workers. Names are case-sensitive, and an explicit allowlist can permit a worker even when it sets disable-model-invocation: true. See the [Local subagent configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

## Select the model for a subagent

In Local, an explicit model passed to runSubagent takes precedence over the custom agent's model preference. Otherwise, the subagent uses its custom-agent preference or the calling conversation's model. An unnamed nested invocation can inherit its caller's subagent configuration.

To request a model, include a name available in your session:

```prompt
Use a subagent with <model name> to review the error handling in this module.
```

Selections are checked against the main model's cost tier. If the requested model exceeds that tier or isn't available, use the error's model suggestions rather than assuming an automatic fallback.

## Nested subagents

This means a subagent invoking another subagent, not a nested chat. Local disables this by default. Turn on setting(chat.subagents.allowInvocationsFromSubagents) to permit it, up to a maximum depth of five, and ensure the worker's tools include agent.

Keep recursive work bounded and include a stopping condition. This Local setting doesn't configure nesting in other harnesses.

## Related resources

* [Create and manage custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md)
* [Optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md)
* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
