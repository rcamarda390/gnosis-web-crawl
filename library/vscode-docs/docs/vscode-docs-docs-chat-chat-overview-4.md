---
title: "Use chat in VS Code: Image carousel"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code: Image carousel."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-5.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code: Image carousel.

## Image carousel

You can select images or videos in chat responses to open a dedicated carousel view. Media files from tool results (such as the integrated browser, Playwright, or other MCP servers) and inlined in assistant messages are all accessible from the carousel.

On desktop, you can also open an image attached to the chat input and select Mark Up to draw or crop it before sending. See [Mark up an image](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md).

Screenshot showing the image carousel view with multiple images.

To disable the image carousel, set setting(imageCarousel.chat.enabled) to false.

## Review and manage changes

After the AI changes files, review and validate the result before you commit or integrate it. In a Copilot harness session in the editor window, expand the working set feature(editor-working-set) above the chat input to review tracked edits and use Keep or Undo. This works without Git, but doesn't list edits made through terminal commands. Keep clears pending review for edits that are already saved.

You can also select a changed file in a response to open its diff. In the Agents window, use the Changes panel instead of the editor working set. Review controls depend on the harness and interface.

For keyboard and screen reader access to a diff, use the [Accessible Diff Viewer](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).

For harness-specific review controls, requesting revisions, restoring checkpoints, and integrating folder or worktree changes, see [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

## Get notified about chat responses

When you're working in another window or application, VS Code can send you OS notifications to let you know about important chat events, so you don't have to keep checking back.

Use setting(chat.notifyWindowOnResponseReceived) to configure when you receive an OS notification when a chat response is received. The notification includes a preview of the response, and selecting it brings focus to the chat session.

Use setting(chat.notifyWindowOnConfirmation) to configure when you receive an OS notification when the agent needs your input or confirmation to continue.

Both settings have three possible values:

* off: never show notifications
* windowNotFocused (default): show notifications only when the VS Code window is not focused
* always: show notifications even when the VS Code window is in focus

> [!TIP]
> Set the value to always if you want to stay aware of chat activity while working in other parts of VS Code, such as when running long agent tasks in the background.

## Find text in a chat session

Press kb(workbench.action.chat.find) to search the entire conversation. Find is available in the Chat view, chat editor tabs, and the Agents window. It searches prompts and responses, including off-screen content and code blocks.

Use kb(workbench.action.chat.findNext) and kb(workbench.action.chat.findPrevious) to navigate between matches. When a match is inside a collapsed Completed N steps section, navigating to the match expands the section. Use the Match Case, Whole Word, and Regular Expression options to refine the results.

> [!NOTE]
> Find is not available in Quick Chat or inline chat. It does not search text inside tool pills or collapsed reasoning.

## Navigate between prompts in a chat session

Use the following keyboard shortcuts to navigate between prompts in a chat session:

* kb(workbench.action.chat.previousUserPrompt): Go to the previous prompt in the chat session.
* kb(workbench.action.chat.nextUserPrompt): Go to the next prompt in the chat session.
* kb(workbench.action.chat.previousCodeBlock): Go to the previous code block in the chat session.
* kb(workbench.action.chat.nextCodeBlock): Go to the next code block in the chat session.

To inspect a chat response character by character or line by line with a keyboard or screen reader, run Open Accessible View (kb(editor.action.accessibleView)). Learn more about the [Accessible View](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).
