---
title: "AI settings reference: Chat experience (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Chat experience (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-4.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Chat experience (cont. 1).

## Chat experience (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.persistentProgressVerbosity) _(Experimental)_<br/>Control reasoning and tool-call details while persistent progress is active. compact previews running tool calls and collapses completed groups, verbose keeps tool calls expanded, and conversation groups reasoning and tool calls into collapsed sections. | "compact" |
| setting(chat.notifyWindowOnConfirmation)<br/>Configure when to show an OS notification when user input is needed in a chat session: off to never show notifications, windowNotFocused (default) to show notifications only when the VS Code window is not focused, always to always show notifications. | "windowNotFocused" |
| setting(chat.notifyWindowOnResponseReceived)<br/>Configure when to show an OS notification when a chat response is received: off to never show notifications, windowNotFocused (default) to show notifications only when the VS Code window is not focused, always to always show notifications. | "windowNotFocused" |
| setting(chat.requestQueuing.defaultAction)<br/>Configure the default action for the Send button while a request is in progress: queue adds the message to the queue, steer signals the current request to yield. | "queue" |
| setting(chat.math.enabled) <br/>Enable or disable math rendering with [KaTeX](https://katex.org) in chat. | false |
| setting(chat.htmlPreview.enabled)<br/>Render [HTML previews](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in Agents window responses. When off, preview blocks appear as source code. | false |
| setting(chat.nativeComponents.enabled) _(Experimental)_<br/>Render [native visuals](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md), such as metrics, tables, and bar charts, in Agents window responses. When off, visual blocks appear as source code. | false |

## Chat experience (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(imageCarousel.chat.enabled)<br/>Enable the image carousel for browsing images from chat responses. Select image pills in tool results or assistant messages to open a carousel view. | true |

## Chat editing and artifacts

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.editor.workingSet.enabled) feature(editor-working-set)<br/>Show the [working set](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for Copilot harness sessions in the editor window, with Keep, Undo, and View All Edits controls. Turn off to show the Changes pill instead. Does not enable the working set for Claude or Codex. In the Agents window, this setting is fixed to false. | true |
| setting(chat.artifacts.enabled) feature(agent-artifacts)<br/>Show the [artifacts panel](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-artifacts.md) in chat. | false |
| setting(chat.artifacts.rules.byMimeType) feature(agent-artifacts)<br/>Rules for extracting artifacts from tool results by MIME type pattern. Maps MIME type patterns (such as "image/*") to a group configuration. | { "image/*": { "groupName": "Screenshots", "onlyShowGroup": true } } |
| setting(chat.artifacts.rules.byFilePath) feature(agent-artifacts)<br/>Rules for extracting artifacts from written files by file path glob pattern. Maps glob patterns (such as "/*plan*.md") to a group configuration. | { "/*plan*.md": { "groupName": "Plans" } } |
| setting(chat.artifacts.rules.byMemoryFilePath) feature(agent-artifacts)<br/>Rules for extracting artifacts from memory tool writes by memory file path glob pattern. Maps glob patterns to a group configuration. | { "**/*plan*.md": { "groupName": "Plans" } } |
| setting(chat.checkpoints.enabled) <br/>Enable or disable [checkpoints](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) in the chat. | true |
| setting(chat.checkpoints.showFileChanges) <br/>Show a summary of file changes at the end of each chat request. | false |
| setting(chat.editRequests)<br/>Enable or disable [editing previous chat requests](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). | "inline" |
