---
title: "Add context to chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/copilot-chat-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add context to chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context-2.md
---

# Add context to chat

> Source: https://code.visualstudio.com/docs/chat/copilot-chat-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add context to chat.

Providing relevant context helps the AI give more accurate responses. Add files, folders, symbols, images, web content, and other information directly to your prompt when you want the AI to consider specific details.

> [!NOTE]
> Unless otherwise noted, the features on this page work in both the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) and the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

For background on what context is and how VS Code assembles it, see [Context concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md).

## #-mentions

You can explicitly add context to your prompt by typing # followed by the context item you want to mention. VS Code supports different types of context items: files, folders, code symbols, tools, terminal output, source control changes, and more.

Type the # symbol in the chat input field to see a list of available context items, or select Add Context (+ icon) in the Chat view to open the context picker.

Screenshot of VS Code Chat view, showing the chat variable picker.

For tool names and context references, see the [Tools and context reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-tools-reference.md).

## Add files as context

Agents can use workspace search and file-reading tools to gather relevant context. A workspace index helps locate code, but doesn't attach every file to the conversation. Add specific files, folders, or symbols by using #-mentions or the context picker when you know which sources the agent should consider.

To provide specific files, folders, or symbols as context, add them to the chat using the following methods:

* #-mention the file, folder, or symbol in your chat message by typing # followed by the name of the file, folder, or symbol.
    To reference a symbol, make sure to open the file containing the symbol in the editor first.

* Drag and drop files or folders from the Explorer view, Search view, or editor tabs onto the Chat view to add them as context.

* Select Add Context (+ icon) and then Files to choose files from disk, or Symbols to select a code symbol.

Use #codebase to request a search for relevant code across the workspace. It doesn't add the entire codebase to the model's context. Learn about [workspace search and indexing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md).

#### Attach files from disk

Use the file chooser to attach files outside your workspace, such as a screenshot or UI mockup from your desktop. You don't need to add their folder to the workspace or open a workspace first.

1. Select Add Context (+ icon) > Files in the chat input.

1. Choose one or more files, including text files or supported images, and then select Attach.

1. Confirm that the attachments appear in the chat input, then enter a prompt about them.

If the selected session supports only image attachments, Files filters the chooser to supported images. It doesn't enable ordinary local-file transfer for those sessions.

## Add files as context (cont. 1)

In sandboxed Copilot harness sessions, attaching a file can grant read access for the session without changing sandbox settings. It doesn't grant write permission or override organization restrictions. See [Read attached files and folders](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).
