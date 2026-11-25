---
title: "Use the Chat view: Work with the agent (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/chat-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Chat view: Work with the agent (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view-4.md
---

# Use the Chat view

> Source: https://code.visualstudio.com/docs/agents/run/chat-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Chat view: Work with the agent (cont. 1).

## Work with the agent (cont. 1)

To show a changed-files summary after each request, enable setting(chat.checkpoints.showFileChanges). Supported tools depend on your harness and installed extensions. For example, you can [work with Jupyter notebooks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-notebooks-with-ai.md) with the required tools installed. In a [remote workspace](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md), the session uses that project's remote context and tools.

If your project is on another machine, see [Work in a remote workspace](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). To make sessions on this machine reachable from other clients, see [Make a host available for remote access](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md).

## Continue in another interface

When you want to coordinate work across projects, select Open in Agents in the application title bar, then select your existing supported session from the sessions list. You don't have to start the task again. Review the [supported session types and continuation steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) first: Local sessions and sessions from the OpenAI Codex extension remain editor-only.

You can also keep using [inline suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md) as you type, or use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md) for a focused edit. These approaches complement the conversation rather than replace it.

## Layout options

With the default chat layout, the Chat view offers several options within the main VS Code window. Choose the layout that best fits your workflow:

* Side bar (default): select New Chat (+) > New Chat, or run the Chat: New Chat command. Best for keeping chat visible alongside your code.

* Editor tab: select New Chat (+) > New Chat Editor, or run the Chat: New Chat Editor command. Best for giving chat more space or comparing sessions side by side.

* Separate window: select New Chat (+) > New Chat Window, or run the Chat: New Chat Window command. Best for multi-monitor setups.

### Open session chats in another area (Experimental)

In VS Code Insiders, use setting(chat.viewSessions.openChatIn) to choose where conversations open when you select a session in a local editor window:

* chatPanel (default): Open the conversation in the Chat view.
* chatArea: Open the conversation in a dedicated chat area beside the Chat view, keeping it separate from your code editors.
* editorArea: Open the conversation as an editor tab. Selecting an already-open session reveals its tab.

Keep setting(chat.viewSessions.orientation) set to sideBySide. With either alternate layout, the Chat view shows the sessions list rather than the open conversation.

Use chatPanel to return to the default layout or work with Local harness sessions.

## Interface overview

The Chat view keeps the agent next to your code, so you can prompt, review, and edit in the same window. With the default chat layout, it has the following main areas:

1. Sessions list: at the top of the view, where you can view and manage your sessions for the current workspace. Learn more about the [sessions list](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

1. Chat conversation: in the center, where you see the conversation history and the agent's responses, including the changes it makes to your code.

1. Chat input: at the bottom, where you type prompts and configure the session with the Session Target, Agent, Language model, and Permissions controls.

Screenshot showing the Chat view with the sessions list, conversation, and chat input.

> [!TIP]
> To inspect a chat response with a keyboard or screen reader, run Open Accessible View (kb(editor.action.accessibleView)). Learn more about the [Accessible View](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).
