---
title: "AI settings reference: Agent Host (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent Host (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-15.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-17.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent Host (cont. 2).

## Agent Host (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentHost.devContainer.enabled)<br/>Show Use Dev Container for eligible local folders and folders on SSH, Tunnel, or WSL hosts, and [run sessions in the project's Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). | true |
| setting(chat.agentHost.devContainer.environments.enabled) _(Experimental)_<br/>[Create standalone Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) from Remote Environments on this computer or connected SSH, Tunnel, or WSL hosts with Docker. Requires setting(chat.agentHost.devContainer.enabled) and setting(chat.remoteAgentHostsEnabled). | false |
| setting(chat.agentHost.devContainer.handoff.enabled) _(Experimental)_<br/>Let agents [create a Dev Container and continue a task in a new session inside it](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). Requires setting(chat.agentHost.devContainer.environments.enabled) and also provides the remote session tools. | false |
| setting(chat.agentHost.devContainer.stateVolume.enabled) feature(dev-container-state-volume)<br/>[Preserve user and agent state across Dev Container rebuilds](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) in the Agents window with a per-container volume. Applies to newly created containers, not existing ones. | false |
| setting(chat.agentHost.cloudSandbox.enabled) feature(cloud-sessions)<br/>Create and discover [cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md). In the Agents window, use cloud sessions instead of the Copilot cloud agent workflow on GitHub Actions for new Cloud sessions. Requires setting(chat.remoteAgentHostsEnabled) and service access. | false |

## Agent Host (cont. 3)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentHost.cloudSandbox.autoConnectOnOpen) feature(cloud-sessions)<br/>Connect to or wake a cloud environment when opening or restoring its chat in the Agents window. Turn off to wait until you start composing or explicitly connect. | true |
| setting(chat.agentHost.cloudSandbox.earlyPreparation) feature(cloud-sessions)<br/>Prepare an eligible cloud environment while composing a new Cloud chat. This can allocate compute before the prompt is sent. | false |
| setting(chat.agentHost.agentOrchestrationLimits) _(Experimental)_<br/>Control [per-session creation and messaging limits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) over a sliding one-hour window and recursive session creation depth. Set to off to remove the limits without changing confirmation or validation requirements. | "on" |
| setting(chat.remoteAgentHostsEnabled) _(Experimental)_<br/>Turn off to prevent this client from connecting to [remote machines for agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) or [cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md). | true |
| setting(chat.remoteSessions.tools.enabled) _(Experimental)_<br/>Provide built-in tools for agents to discover connected remote machines, create and inspect remote sessions, and send messages between sessions. Requires setting(chat.remoteAgentHostsEnabled). Turning this off doesn't disconnect machines or stop remote sessions that are already running. | false |
