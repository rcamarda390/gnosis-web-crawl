---
title: "Agent Host architecture"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agent-host.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent Host architecture."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host-2.md
---

# Agent Host architecture

> Source: https://code.visualstudio.com/docs/agents/concepts/agent-host.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Host architecture.

The Agent Host is a dedicated process that runs agent harnesses and manages their sessions. Separating session execution from an individual window lets you work with the same session across interfaces and run agents close to your code and development tools.

This article explains the process boundaries, execution environments, session lifetime, and client dependencies for integrations that use the Agent Host. You don't need this architecture background to use agents. To identify the harness a session uses or compare Local and Copilot, see [Choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). For session-management tasks, see [Manage sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

<a name="why-a-dedicated-agent-host"></a>

## What this architecture enables

Separating the agent from the window that displays it provides these capabilities:

* Shared sessions: multiple clients can observe and control the same session, staying in sync.
* Remote execution: the host can run next to the workspace on another machine while clients connect from elsewhere.
* Independent execution: an agent session can continue without a connected editor while the host and its execution environment remain running. Tools provided by a client still require that client.
* Multiple agent implementations: different agent runtimes plug into one host-facing interface and present common session concepts to clients.
* Dedicated process: agents run in their own process, where they won't be blocked by busy extensions.

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access.

## Process architecture

The components have different responsibilities:

* Client: the Chat view, Agents window, or browser interface that displays a session and sends your requests.
* Agent harness: the implementation that coordinates the model, tools, and agent workflow.
* Agent Host: the process that runs supported harnesses and owns their sessions, independently of the clients displaying them.

The extension host remains responsible for extensions. Extensions can contribute tools, MCP servers, and custom agents without running the agent harness itself. Tools from extensions are available only in chats in an editor window where the extension is running.

Screenshot showing VS Code communicating with extension-host customizations and the Agent Host, which contains adapters for Copilot, Claude, and Codex.

The Agent Host can run as a local utility process or as a standalone server on a remote machine. VS Code uses a message port for local IPC and AHP JSON-RPC over WebSocket for remote connections.

Agent adapters run inside the Agent Host process. An adapter translates between its agent runtime and the common Agent Host Protocol (AHP) session model.

<a name="local-and-remote-hosts"></a>
