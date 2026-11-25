---
title: "Use the Chat view: Sessions list layout"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/chat-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Chat view: Sessions list layout."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view-3.md
---

# Use the Chat view

> Source: https://code.visualstudio.com/docs/agents/run/chat-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Chat view: Sessions list layout.

## Sessions list layout

With the default chat layout, use the toggle control in the top-right corner of the Chat view to switch between two layouts:

* Compact: The sessions list and conversation share the same panel. Select a session to open it, then use the back button to return to the list.
* Side-by-side: The sessions list stays visible next to the conversation. Select a session to open its details. Use setting(chat.viewSessions.orientation) to configure the orientation.

To hide or show the list, right-click in an empty chat and toggle Show Sessions, or use setting(chat.viewSessions.enabled). For filters and session actions, see [Find and resume a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Switch chats within a session

With a harness that supports multiple chats, a session can contain a main chat and nested sessions. In the Sessions view, expand the main chat row and select a nested session to open its conversation.

You can continue nested sessions created in the Agents window without starting a new conversation. For creation steps, navigation options, and interface-specific controls, see [Run multiple chats in a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Session status indicator (Experimental)

Use setting(chat.agentsControl.enabled) to show a session status indicator in the title-bar command center. It provides access to sessions without switching views.

Screenshot showing the session status indicator in the command center with unread and in-progress badges.

* Select the unread sessions badge to filter the sessions list to conversations with new messages.
* Select the in-progress sessions badge to filter to sessions with running agents.
* Select the sparkle icon for chat and session management options.

## View sessions on the welcome page

Set setting(workbench.startupEditor) to agentSessionsWelcomePage to show recent sessions, an embedded chat widget for new tasks, and quick actions on the welcome page at startup. The startup page opens when no editors are restored from the previous session.

## Next steps

* [Chat interaction controls](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) - send and steer requests, add context, and navigate a conversation.
* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) - organize, archive, and fork sessions.
* [Use the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) - work with agents across multiple projects.
