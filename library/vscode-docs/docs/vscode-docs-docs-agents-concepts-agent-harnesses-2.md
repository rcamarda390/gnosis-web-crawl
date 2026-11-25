---
title: "Understand agent harnesses: Model access"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand agent harnesses: Model access."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses-3.md
---

# Understand agent harnesses

> Source: https://code.visualstudio.com/docs/agents/concepts/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand agent harnesses: Model access.

## Model access

You can access models through GitHub Copilot, another account supported by the selected harness, or a configured model provider that uses your API key. Access might require a subscription or usage-based billing. The service that provides access is not necessarily the model developer. For example, Copilot can provide access to Claude-family models developed by Anthropic.

Model access and harness choice are separate. A Copilot subscription can provide access to models in multiple supported harnesses, but signing in does not make every harness available. Each harness determines which models and access options it supports. Selecting a Claude model in the Copilot harness does not switch to the Claude harness. Your account and organization policies also affect availability. Learn how to [configure model access and choose a model](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

## Harness and host

The harness determines agent behavior. A host runs the harness and manages its sessions. The Chat view and Agents window are interfaces that display and control supported sessions, not harnesses themselves.

You don't need to understand host processes to choose a harness. For process boundaries, session lifetime, and client-dependent tools, see the optional [Agent Host architecture reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md).

## Understand what the harness choice changes

The selected harness defines the agent implementation. Depending on the harness and your configuration, this choice affects:

* Tools and capabilities: which built-in, extension-provided, [MCP](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md), or provider-specific tool integrations the agent supports, and how the harness routes tool calls.
* Model options: which language models the harness offers and how it configures requests to them.
* Agent workflows: which provider-specific commands, customizations, and session features are available.
* Permissions: which approval modes and tool permission settings the harness supports.

The harness choice does not by itself determine where the language model runs or whether code changes go into a folder or worktree. Those choices depend on the models, execution environments, and isolation options that the harness supports.

<a name="map-session-targets-to-harnesses"></a>

## Map Session Target choices to harnesses

The Session Target UI control presents harnesses and the Cloud execution target together. Two names need special care:

* Local feature(local-harness) is a harness name, not the only way to run agents on your machine. Other harnesses can also work with local files.
* Cloud is an execution target, not a separate harness. It uses the Copilot harness in a managed environment, even when you select a model from another provider.

For the available choices and setup requirements, see [compare agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

> [!NOTE]
> Claude and Codex harness integrations are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access. Selecting a Claude or OpenAI model in the Copilot harness is a separate choice and does not switch harnesses.
