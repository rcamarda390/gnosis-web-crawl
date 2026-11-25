---
title: "Organize and triage agent sessions: Acknowledge, defer, or finish work"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Organize and triage agent sessions: Acknowledge, defer, or finish work."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions-3.md
---

# Organize and triage agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organize and triage agent sessions: Acknowledge, defer, or finish work.

## Acknowledge, defer, or finish work

Right-click a session to choose a triage action. You can select multiple sessions to apply the same action together. Acknowledge is also available in the session's toolbar.

| Action | Effect |
|---|---|
| Acknowledge | Clear the current activity. Unpinned sessions move to Acknowledged. New activity or a new notification clears the acknowledgement. |
| Put on Hold | Keep the session in On hold until you explicitly resume it. New activity and reloads don't release it. |
| Snooze | Move the session to On hold until the chosen time, without returning early on new activity. Choose Until New Activity instead to return on new activity or a new notification. |
| Return to Inbox | Clear the triage choice. The session returns to the category appropriate to its current activity, not necessarily Inbox. |
| Archive or mark as done | [Archive the session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), which can also clean up its worktree or container. |

> [!IMPORTANT]
> Acknowledging, holding, or snoozing a session doesn't stop its agent, mark it as read, or archive it. Opening or reading a conversation doesn't acknowledge its activity.

When an acknowledgement or snooze ends, unpinned sessions return to the category matching their current activity. Triage choices persist after reloading the window.

You can also drag one or more sessions onto Pinned, On hold, or the archive section to apply the corresponding action. To release a hold or snooze, select Return to Inbox or drag the session into the category matching its current activity.

Turn off the Inbox toggle to restore your previous grouping. Your custom organization and saved triage choices are preserved.

## Work through the Inbox

Use setting(sessions.list.inboxAutoAdvance) to choose where focus moves after you send a reply or explicitly approve a tool request in an Inbox conversation.

| Value | Behavior |
|---|---|
| auto (default) | Open another visible Inbox conversation, unless a screen reader is attached. |
| on | Open another visible Inbox conversation, even with a screen reader attached. |
| off | Stay in the current conversation. |
| newSession | Open New Session with its input focused, even with a screen reader attached. |

Advancing to another Inbox conversation respects your workspace and environment filters. If none remain visible, focus moves to the Inbox heading.

Starting a new session, replying outside Inbox, and background actions don't trigger auto-advance. Neither do denied or automatic approvals.

## Fix checks and address comments from the sessions list

feature(sessions-list-inline-actions)

Ask an agent to resolve failing checks or existing review feedback without leaving your current conversation. These actions work across grouping modes and don't require Inbox mode.

1. Enable setting(sessions.list.inlineActions) in Settings (kb(workbench.action.openSettings)). It is off by default.

1. Select Fix Checks, Address Comments, or Fix Checks & Address Comments beneath the relevant session or nested chat. The combined action addresses checks and comments for the same pull request.

The request runs in that row's chat without opening it or changing your active draft. A top-level session row targets its main chat. Selecting multiple rows doesn't apply the action to all of them.

Actions appear for chats that have finished responding and can accept requests, with failed required checks or supported review feedback already available. Remote sessions must be connected.

Turning on this setting doesn't start work automatically, enable [agent merge](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), or change permissions. A corresponding pull request action is hidden when agent merge is handling that blocker.
