---
title: "Understand sessions and chats: Hand off a session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand sessions and chats: Hand off a session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions-2.md
---

# Understand sessions and chats

> Source: https://code.visualstudio.com/docs/agents/concepts/sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand sessions and chats: Hand off a session.

## Hand off a session

Handoff continues ongoing work with a different agent configuration and carries the full conversation history and context with it. A handoff can change the [harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md), execution environment, or agent role. Use handoff when another configuration is a better fit for the next part of the task.

For example, use the [Plan agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) to produce a reviewed plan, then hand off to an implementation agent. To work in a [cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md), start a separate session. Cloud sessions don't receive local-session handoffs.

> [!NOTE]
> For Local harness sessions: feature(local-harness) You can also use the Session Target dropdown to hand off an ongoing task to Copilot, Claude, or Codex. This dropdown is available only when starting the handoff from a Local harness session. The destination session uses the selected harness's tools, permissions, and models.

Learn how to [hand off an ongoing session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

## Remote and synced sessions

A session doesn't have to run on your local machine, and it doesn't have to stay on one device:

* Remote sessions run on a machine other than the one you work from. Register that machine as a [GitHub environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) for access across supported Copilot clients. For VS Code-specific access, connect over [SSH or a dev tunnel](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). The host, workspace, and running session stay on the remote machine.
* Cloud sessions feature(cloud-sessions) run in managed cloud environments rather than on a machine you register. [Reopen the existing cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) to reconnect and continue work. This doesn't migrate an existing local conversation, and environment lifetime is managed by the service.
* Synced sessions are backed up to your GitHub account so you can access them across devices. Learn more about [syncing sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md).

Saved history and live execution are different. Access to a conversation doesn't mean its agent is still running or its workspace is available. For work on your own machine, the host must remain running. For cloud sessions, the service manages the environment's lifetime. See [session lifetime and client dependencies](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md) for the architecture details.

## Close a chat or finish work

Closing, marking done, and deleting serve different purposes:

* Close a chat tab: hide the chat from the chat area without deleting its conversation. You can reopen it later.
* Mark a chat as done: remove a completed conversation from the active sessions list while retaining its title and history. Restore it when you want to continue.
* Delete a chat: permanently remove the conversation. Unlike closing or marking done, deletion can't be undone.

These actions organize conversation history; they aren't substitutes for reviewing code or stopping active work. Available actions depend on the chat type and harness. See [manage chats within a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Related resources

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md)
* [Agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md)
