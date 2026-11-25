---
title: "Use chat in VS Code: Send messages while a request is running"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code: Send messages while a request is running."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-3.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code: Send messages while a request is running.

## Send messages while a request is running

You don't have to wait for a response to finish before sending your next message. While a request is in progress, the Send button changes to a dropdown that gives you three options for how to handle the new message.

Screenshot of the Send button dropdown menu showing options to queue, steer, or stop and send a new message.

* Add to Queue: your message waits and sends automatically after the current response completes. The current response finishes uninterrupted.
* Steer with Message: signals the current request to yield after finishing the current tool execution. The current response stops and your new message processes immediately. Use this to redirect the agent when it's heading in the wrong direction.
* Stop and Send: cancels the current request entirely and sends your new message right away.

Stopping a request doesn't undo file edits, terminal commands, or other actions that already completed. To restore affected workspace files and chat history, [restore a checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). Checkpoints don't reverse changes to external services.

For examples of when to steer or stop a request and how to write a focused correction, see [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

The default action for the Send button is configurable. Use setting(chat.requestQueuing.defaultAction) to set it to steer (default) or queue.

### Reorder pending messages

When you have multiple pending messages (queued or steering), you can drag and drop them to change the order in which they are processed. A drag handle appears on hover when more than one message of the same type is pending.

Screenshot of pending messages in the chat input box with drag handles to reorder them.

## Add context to your prompts

Providing the right context helps the AI generate more relevant and accurate responses.

* Implicit context: VS Code can include or suggest editor context, such as the active file or selection. The behavior depends on the interface, harness, and context settings. Attach important files explicitly instead of assuming that opening a file adds its contents to the request. Learn how [implicit context works](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-context.md).

* #-mentions: type # in the chat input to explicitly reference files (#file), folders, symbols, your codebase (#codebase), terminal output (#terminalSelection), or tools like #fetch.

* Vision: attach images, such as screenshots or UI mockups, as context for your prompt.

* Browser elements: select elements from the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) to add HTML, CSS, and screenshot context to your prompt.

Learn more about [managing context for AI](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).
