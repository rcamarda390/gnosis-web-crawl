---
title: "Custom agent file reference: Organization-level agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference: Organization-level agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-3.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference: Organization-level agents.

## Organization-level agents

To share custom agents across multiple workspaces within your organization, you can define them at the GitHub organization level.

VS Code automatically detects organization-level custom agents to which your account has access. These agents appear in the agents dropdown alongside built-in, personal, and workspace agents.

Discovery of organization-level custom agents is enabled by default. To stop showing them in chat, set setting(github.copilot.chat.organizationCustomAgents.enabled) to false.

Learn how to [create custom agents for your organization](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-custom-agents) in the GitHub documentation.

## Harness compatibility

The selected [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) determines which fields and tool names take effect. A shared file location does not imply identical behavior across harnesses.

* Local feature(local-harness) supports the VS Code tool names, subagent configuration, handoffs, and agent-scoped hooks described below.
* Copilot supports custom agent configuration through its runtime. Use the field-specific guidance below and the [Copilot custom agent documentation](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-custom-agents). Local handoffs do not apply. See Copilot-specific configuration for fields recognized by the editor but not forwarded during agent conversion.
* Claude uses its own agent format and runtime behavior.
* Copilot cloud agent has a separate [configuration reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration).

By default, the selected harness determines the editor's completions, hovers, and validation. Set target: github-copilot to interpret the file with the Copilot schema, or target: vscode to use the Local schema. The target field overrides file interpretation, not the harness that runs your session.

The editor identifies attributes that aren't supported by the effective target. For example, Local doesn't accept skills or mcp-servers, and Copilot doesn't accept handoffs, agents, argument-hint, or advancedOptions.

## Edit a custom agent file

Use completions and hover details in an .agent.md file to choose values for the intended harness. An explicit target overrides how the editor interprets the file, but doesn't switch your session's harness.

For Copilot-assisted editing, set target explicitly when you need target-specific guidance. Without an explicit target, the file context supplied to Copilot describes only shared attributes and doesn't suggest target-specific model or tool values. This differs from normal editor completions, which follow the selected harness.

Hover a value to inspect its details or availability. The editor refreshes validation as harness inventories change. Unknown-value hints depend on discovery completing, so the absence of a hint while discovery is pending doesn't confirm that a value is available.

Select the intended harness before editing, then try the agent in that harness to verify its behavior. Editor feedback doesn't replace checking which tools and skills the running agent can use. See [Verify your custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

## Header fields

Fields are optional unless noted. Defaults and harness-specific behavior are listed where applicable.
