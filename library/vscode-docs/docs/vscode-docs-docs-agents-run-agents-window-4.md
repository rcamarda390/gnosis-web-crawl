---
title: "Use the Agents window: Ask the agent to schedule a follow-up"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Ask the agent to schedule a follow-up."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-5.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Ask the agent to schedule a follow-up.

## Ask the agent to schedule a follow-up

You can ask the agent to schedule a text-only request in the same conversation:

```prompt
In 30 minutes, remind me in this chat to review the test results.
```

An explicit one-time request doesn't require a separate Create it message. Review the scheduling tool approval if prompted. Scheduling doesn't approve future tool actions.

The request targets the exact calling conversation unless you explicitly ask for a new session. You can also ask the agent to reschedule, cancel, or send a pending request now. Use the chat UI for requests with attachments.

## Work with multiple sessions

You can run multiple agent sessions in parallel, either in the same project or across different projects. Each session has its own conversation and task context, so you can delegate independent work and review one result while another session continues. For example, one session can implement a feature in one project while another investigates a bug in a different project.

Use separate sessions for independent tasks you want to track and review separately. For related conversations you want to keep together, work with multiple chats in a session.

To add another task, select New Session, choose its project, and submit a prompt. You don't need to wait for the other sessions to finish. Switch between them in the sessions list to check progress, answer questions, or give feedback. Sessions can run in parallel without being displayed side by side. Arrange sessions in a grid when you want to keep several conversations visible.

For parallel changes in the same repository, use separate worktrees to keep edits apart. Separate sessions or chats don't automatically isolate files: those using the same folder can edit the same files. Choose tasks that can proceed independently. If one depends on another's result, complete that prerequisite first. For a walkthrough, follow [Delegate two tasks without mixing their changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md).

Use the sessions list to check status and change statistics. Select a session to inspect its conversation:

* If it needs input, answer its question or review the approval request.
* While it works, check that its changes stay within the task's scope. Send corrections to that session, not another task's conversation.
* When it finishes, review and validate the result. A completed response isn't proof that the task is correct.

## Work with multiple sessions (cont. 1)

Confirm the active session before sending feedback or running commands. For steering and stopping requests, see [Use chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md). To group, pin, or prioritize sessions that need attention, see [Organize and triage sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md).

## Arrange sessions in a grid

To keep two sessions visible, right-click a session in the list and select Open to the Side. To start another session without replacing the current pane, hold kbstyle(Alt) (kbstyle(Option) on macOS) and select New Session.

Drag a session to the top, bottom, left, or right edge of another session to create a horizontal or vertical split. A placement preview shows where the session appears.

<video src="../images/agents-window/sessions-grid.mp4" title="Video showing agent sessions arranged in a grid in the Agents window." autoplay loop controls muted></video>

Only one pane is active at a time. Selecting another session in the list replaces an unpinned active view.

When multiple panes are visible, use the session header's Session Layout menu to arrange or resize them. Maximize expands one pane, and Restore Size returns to the grid. These actions are separate from Session Layout.
