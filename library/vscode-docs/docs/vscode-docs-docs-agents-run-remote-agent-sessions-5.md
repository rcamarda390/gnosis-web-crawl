---
title: "Run and manage remote agent sessions: Use remote sessions in the Chat view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Use remote sessions in the Chat view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-6.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Use remote sessions in the Chat view.

## Use remote sessions in the Chat view

Use the Chat view to work with an agent alongside the editor, terminal, and debugger. Open a remote workspace to work with code on another machine.

The Environment picker and connected-host list belong to the Agents window. The editor's Chat view uses the separate workflows below.

### Work in a remote workspace

To edit and debug a remote project alongside chat, [open the project through Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), such as with the [Remote - SSH extension](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md), then [start a chat](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) in that editor window.

The chat uses the remote project's context and tools while the editor runs on the client machine.

Opening the remote project isn't the same as reopening an existing agent conversation. To continue a task, select its session from the sessions list if it is available in that window. Don't assume that opening the same repository starts or resumes a session from another application.

### Share this machine from the Chat view

The Remote Connections control in the Chat view enables access to the machine running the agent. It doesn't connect the editor to another machine. In a local editor window with an Agent Host-backed session, follow Make a host available for remote access to use GitHub environments or dev tunnels.

## Disconnect or stop sharing

For an SSH, WSL, or tunnel remote shared as a GitHub environment, you can keep sharing when you disconnect to continue its sessions through that environment.

* Disconnect a client to end that client's connection. This doesn't stop the host or its running tasks.

* Stop sharing the host by opening Remote Connections on the host and selecting Off. This stops sharing without changing the preferred connection method.

* Stop an agent task in its session when you want to halt active work. Disconnecting or turning sharing off is not a task-cancellation action.

The setting(chat.agentHost.remoteConnections) setting records your preferred connection method. Changing the setting directly turns sharing off. To start sharing, select the method in Remote Connections.

In the installed Agents window, discovering a machine doesn't connect to it for the first time. Connect explicitly. With setting(chat.remoteAgentHostsAutoConnect) on, previously connected online environments can reconnect for the same profile and account. Explicitly disconnecting suppresses automatic reconnection until you connect manually again.
