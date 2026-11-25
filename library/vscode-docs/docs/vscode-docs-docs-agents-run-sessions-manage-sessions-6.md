---
title: "Manage agent sessions in VS Code: Monitor progress and switch conversations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage agent sessions in VS Code: Monitor progress and switch conversations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions-7.md
---

# Manage agent sessions in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage agent sessions in VS Code: Monitor progress and switch conversations.

## Monitor progress and switch conversations

Use the sessions list to check session status, harness, and file changes. Select a session to inspect its response or provide input. Before integrating its work, [review the code edits and validate the result](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

For sessions with multiple chats, progress and unread indicators belong to each chat. The session remains in progress while any chat is working, and the session header Changes pill combines their edits.

{% tabs id="chat-surface" %}
{% tab label="Agents window" %}

Select a nested session in the list or, in the Multiple presentation, select its chat tab. Use the Chats dropdown to show or hide chats. To reopen the last closed chat, press kb(sessions.chatCompositeBar.reopenLastClosedChat).

To rename a chat, select Rename from its tab's context menu. Chat titles are independent of the session title.

To keep conversations visible together, [arrange chat tabs in split groups](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md). For separate top-level sessions, [arrange sessions in a grid](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

{% /tab %}
{% tab label="Chat view" %}

Show the sessions list in the [side-by-side layout](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md), expand the main chat row, and select a nested session. Select the main row to return to the main conversation. Each chat retains its messages and unsent draft when you switch.

Right-click a nested session and select Open as Editor for an editor tab, or Open to the Side for another editor group.

Side chats also appear beneath their parent in the sessions list. Use the Agents window to view [read-only subagent chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

{% /tab %}
{% /tabs %}

## Monitor progress and switch conversations (cont. 1)

For optional ways to keep track of work, configure [application icon badges (Preview)](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md), the [title-bar status indicator (Experimental)](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md), or the [sessions welcome page](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md).

To have an agent create sessions, read another conversation's context, or send follow-up messages, see [Coordinate work across sessions with tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Keep long conversations focused

The context window control in the chat input shows how much context the active chat uses. Hover over it for token counts, a category breakdown, and the session's total AI credits. Available context depends on the model.

Screenshot showing the context window usage control in the Chat view input.

### Compact conversation context

Compaction summarizes earlier history to free context space and reduce tokens sent with subsequent requests. Conversations compact automatically when the context window fills. To turn this off, set setting(github.copilot.chat.summarizeAgentConversationHistory.enabled) to false.

For manual compaction in Local, Copilot, or Claude sessions:

* Type /compact, optionally adding what to retain, such as /compact focus on the database schema decisions.
* Select the context window control, then Compact Conversation.

For a fresh conversation instead of a summary, start a nested session or a new session. Neither clears saved files, custom instructions, or persistent memory. To undo code changes, [review and revert them](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

Stable context and forks can preserve prompt caching to reduce cost and latency. Learn about [AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md) and use the [Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md) to investigate cache hits.
