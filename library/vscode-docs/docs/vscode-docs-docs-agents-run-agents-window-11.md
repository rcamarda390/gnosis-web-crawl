---
title: "Use the Agents window: Schedule recurring tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Schedule recurring tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-10.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Schedule recurring tasks.

## Schedule recurring tasks

Automations run saved agent tasks on a schedule or, for cloud automations feature(cloud-automations), in response to supported repository events. To turn a completed task into an automation, enter /automate in its chat. To start from a new idea, select Automations in the sidebar, and then select Create with Agent. Follow the [chat-based creation workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) to review the proposal, save it, and check a first run.

## Configure the Agents window

You can personalize chat, adjust the window layout, configure settings and extensions, and choose how Markdown files open. See [Configure the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md) for all window-specific options.

For other interaction options, use [Voice Mode](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) feature(voice-mode) or [canvases](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md) feature(canvases) where supported.

By default, the Chats group remains visible even when empty. Set setting(sessions.list.showEmptyDefaultGroups) to false to hide empty default groups.

### Configure isolation defaults

The setting(sessions.useWorktree) setting controls the initial isolation choice for a workspace that hasn't started a session before. After you start a session, VS Code remembers that workspace's isolation choice instead. The branch selection isn't remembered.

For dependencies and ignored files, see [Prepare a worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

## Limitations

* Sessions that use the [experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) can run in both the Agents window and the main VS Code window. Local harness sessions feature(local-harness) and Codex sessions from the OpenAI extension run only in the main VS Code window.

* Copilot Cloud sessions are only supported for GitHub-backed repositories. For non-GitHub projects, you can still use Copilot in the Agents window.

* The agents dropdown currently doesn't have the plan agent. You can use the /plan command in a Copilot or Claude agent session. In Copilot harness sessions, the plan agent is also automatically invoked when you ask it to create a plan.

* Running multiple chats in a single session is currently supported for sessions that use the Copilot or Claude harness.

* Multi-root sessions are not yet supported in the Agents window. You can ask the agent to work across projects in a single session.

## Next steps

* [Use chat in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) - send and steer requests, add context, and navigate conversations.
* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) - organize, fork, archive, and export sessions.
* [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) - inspect, revise, or undo agent changes.
