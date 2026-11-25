---
title: "Organize and triage agent sessions: Move chats between sessions (Experimental)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Organize and triage agent sessions: Move chats between sessions (Experimental)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions-2.md
---

# Organize and triage agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/sessions/organize-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organize and triage agent sessions: Move chats between sessions (Experimental).

## Move chats between sessions (Experimental)

Enable setting(chat.agentHost.moveChats.enabled) in the Agents window to reorganize conversations. It is on by default in Insiders.

> [!NOTE]
> These moves change how conversations are grouped, not where they work. History and working folders are preserved, including worktrees and temporary folders. Conversations sharing a worktree still share file changes after a move or promotion.

Reorder nested sessions: Select Filter Sessions > Ordering > Created to retain a manual order. Drag a nested session above or below a sibling, or use Move Up and Move Down in its context menu. With the row focused, use kb(sessionsViewPane.moveChatUp) or kb(sessionsViewPane.moveChatDown). Available commands depend on the row's position, and the order persists after reopening the window.

Move a conversation:

* Select Move to Session from a nested session's context menu to choose a destination session.
* Drop a nested session on another session to append it, or on the top or bottom half of a nested row to insert it there. Hover over a collapsed destination to expand it.
* Select Move to New Session from a nested session's context menu, or drag it to empty space below the list or a section header. Send at least one prompt before moving it to a new session.
* Drag a top-level session containing only one chat onto the center of another session, or above or below one of its nested rows, to nest it.

Source and destination must use the same host, the destination must support multiple chats, and neither session can be archived. By default, they must also use the same harness. Enable [mixed-harness chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) to move chats between sessions that use different harnesses. The moved chat keeps its harness, model, and permission settings rather than adopting the destination session's settings.

## Move chats between sessions (Experimental) (cont. 1)

In Pinned and custom groups, dropping near a top-level row's top edge can reorder it instead of nesting it. An insertion line indicates reordering, and a highlighted destination indicates nesting.

A chat moved to a new session inherits the parent's custom group, but not its pinned state. A workspace-less conversation moved to a top-level session appears in Chats.

Moves don't ask for confirmation. A notice shows progress and the result. Select Undo within 10 seconds to restore the previous parent and position. A streaming response continues after a move. Linked subagent conversations, pull requests, and [agent merge monitoring](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) stay with the conversation, including after undo.

To change working files rather than grouping, [move the chat to another folder or worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Related resources

* [Finish and restore sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Review and revert agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
