---
title: "Run and manage remote agent sessions: Troubleshoot remote sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Troubleshoot remote sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-9.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Troubleshoot remote sessions.

## Troubleshoot remote sessions

| Symptom | What to check |
|---------|---------------|
| Remote connection options are missing | Confirm that setting(chat.remoteAgentHostsEnabled) is on. Turning it off prevents this client from connecting to remote agent hosts. For GitHub environments, also check the feature-specific requirements below. |
| The host is offline or won't connect | Keep the host awake and online, with its application or Agent Host running. Connecting to an offline registered machine doesn't start the host. Use connection troubleshooting for diagnostics and recovery actions, or check [SSH setup](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md) or [dev tunnel setup](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) for your connection method. |
| A session is missing | Check the connected host, supported session types, workspace group, and [sessions list filters](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). Starting a new session doesn't resume a missing one. |
| A transcript is visible but can't accept messages | Reconnect to the host. A cached transcript or [synced history](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md) is not a live connection. |
| Sandbox trusted CA is not installed appears, or sandboxed tools report certificate errors | For Windows and macOS hosts, follow the [remote certificate-trust steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). Run the certificate commands on the host, not the client computer. |

## Troubleshoot a connection (Experimental)

In the Agents window, use Troubleshoot Connection to review connection details and find suggested recovery actions.

1. Run Agents: Manage Remote Environments from the Command Palette (kb(workbench.action.showCommands)).

1. On the environment's row, select More Actions (...) > Troubleshoot Connection.

1. Review the details and follow the suggested actions for your connection type. Retry the connection after addressing the problem.

When a connection attempt in Remote Environments fails, select Troubleshoot in its notification while the editor remains open to reach the same page.

Use Open Diagnostic Report to review the collected details, or Copy Report to copy them. Reports can include names, addresses, and local logs for all environments. Review the report and remove sensitive details before sharing.

> [!CAUTION]
> Restart Distribution stops all programs and agent sessions in that WSL distribution before reconnecting. Save your work first.

## Troubleshoot GitHub environments

For host connectivity or missing sessions, start with the common checks.

| Symptom | What to check |
|---------|---------------|
| GitHub environments or the connection command is missing | Check feature availability, setting(chat.agentHost.githubEnvironments.enabled), setting(chat.remoteAgentHostsEnabled), and [organization policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). |
| The machine isn't listed | Confirm that sharing is on at the host and both clients use the same account. Refresh the environment picker. |
| A discovered machine doesn't connect automatically | In the installed Agents window, connect explicitly the first time. Automatic reconnection requires setting(chat.remoteAgentHostsAutoConnect) and a previously connected online environment for the same profile and account. In the browser, prior connection history isn't required. After an explicit disconnect, connect manually again. |

## Related resources

* [Use the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) - agent-first workflows across multiple projects.
* [Developing with Remote Tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) - set up and manage dev tunnels.
* [Agent Host architecture](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md) - technical details about remote connections and session execution.
