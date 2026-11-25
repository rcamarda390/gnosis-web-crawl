---
title: "Inline chat and Quick Chat: Use terminal inline chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/inline-chat.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Inline chat and Quick Chat: Use terminal inline chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md
---

# Inline chat and Quick Chat

> Source: https://code.visualstudio.com/docs/chat/inline-chat.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inline chat and Quick Chat: Use terminal inline chat.

## Use terminal inline chat

You can bring up terminal inline chat in the [integrated terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) to get help with shell commands or ask terminal-related questions.

To use terminal inline chat:

1. Open the terminal in VS Code by selecting the View > Terminal menu item or using the kb(workbench.action.terminal.toggleTerminal) keyboard shortcut.

1. Start terminal inline chat by using the kb(workbench.action.terminal.chat.start) keyboard shortcut or running the Terminal Inline Chat command in the Command Palette.

1. Type your prompt in the chat input field and press kbstyle(Enter).

Screenshot showing that you can ask complex questions like "list the top 5 largest files in the src dir"

1. Review the response and select the Run (kb(workbench.action.terminal.chat.runCommand)) to run the command in the terminal

    Alternatively, select Insert (kb(workbench.action.terminal.chat.insertCommand)) to insert the command into the terminal and modify it before running.

## Change the model for inline chat

You can change the language model that is used for editor inline chat. To configure the default model for inline chat, use the setting(inlineChat.defaultModel) setting. The setting lists all available models from the model picker.

If you change the model during an inline chat session, the selection persists for the remainder of the session. After you reload VS Code, the model resets to the value specified in the setting(inlineChat.defaultModel) setting.

Learn more about [choosing the right model for your task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

## Use Quick Chat

Quick Chat provides a lightweight chat panel that opens at the top of the editor. Use it for quick questions and short interactions without opening the full Chat view or leaving your current workflow.

> [!NOTE]
> Quick Chat in the editor window differs from [quick chats in the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md), which are workspace-free conversations that appear in the sessions list.

To open Quick Chat, press kb(workbench.action.quickchat.toggle) or select Quick Chat from the Chat menu in the title bar.

Type your prompt and press kbstyle(Enter) to get a response. Quick Chat supports the same #-mentions and @-mentions as the Chat view for adding context. Select the Open in Chat view button to continue the conversation in the full Chat view.

## Related resources

* [Use chat in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md)
* [Add context to your chat prompt](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md)
* [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md)
* [AI language models in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md)
