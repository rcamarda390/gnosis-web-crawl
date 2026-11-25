---
title: "AI settings reference: Agent tools"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent tools."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-8.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent tools.

## Agent tools

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.tools.compressOutput.enabled) _(Preview)_<br/>Compress large terminal output before sending it to the model to reduce context window usage. Collapses unchanged diff hunks, drops lockfile diffs, and strips install progress. | false |
| setting(chat.tools.terminal.autoReplyToPrompts) <br/>Automatically reply to terminal prompts with a default answer. | false |
| setting(chat.permissions.assisted.instructions)<br/>Give the [Assisted permissions reviewer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) instructions for Copilot sessions. Applies to open sessions without overriding permission rules, organization policy, or sandbox restrictions. | "" |
| setting(chat.tools.terminal.terminalProfile.<platform>)<br/>Configure which terminal profile to use for chat terminal commands on each platform. | "" |
| setting(chat.tools.terminal.outputLocation) _(Experimental)_<br/>Configure where terminal command output appears: inline in chat or in the integrated terminal. | "chat" |
| setting(chat.tools.terminal.outputReflow)<br/>Reflow [integrated-terminal output previews](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) to fit the chat width. Turn this off to preserve the terminal's column width and scroll horizontally. | true |
| setting(chat.tools.terminal.enforceTimeoutFromModel) _(Experimental)_<br/>Control whether to enforce the timeout value that the agent specifies for terminal commands. When enabled, the agent stops tracking the command after the specified duration and returns the output collected so far. | true |
| setting(chat.sendElementsToChat.enabled)<br/>Enable sending elements from the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) to the Chat view as context. | true |
| setting(chat.sendElementsToChat.attachCSS)<br/>Include CSS styles when adding elements from the integrated browser to chat context. | true |

## Agent tools (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.sendElementsToChat.attachImages)<br/>Include images when adding elements from the integrated browser to chat context. | true |
| setting(workbench.browser.enableChatTools)<br/>Enable [browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) that let agents interact with pages in the integrated browser. | true |
