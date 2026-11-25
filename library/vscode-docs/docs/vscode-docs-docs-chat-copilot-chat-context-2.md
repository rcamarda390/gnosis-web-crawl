---
title: "Add context to chat: Add project and GitHub context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/copilot-chat-context.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add context to chat: Add project and GitHub context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context-3.md
---

# Add context to chat

> Source: https://code.visualstudio.com/docs/chat/copilot-chat-context.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add context to chat: Add project and GitHub context.

## Add project and GitHub context

When you start a session in the Agents window, the first folder or repository you select is the primary execution workspace. It determines where the agent runs and changes files.

You can attach project and GitHub context to a request:

* In the Agents window, select Folder or Repository to attach another project. An attached project provides request context and doesn't become another workspace root.

* In any chat input, select Add Context (+ icon), and then select Issue... or Pull Request.... If multiple GitHub repositories are available, select a repository before you choose the issue or pull request.

* Paste a GitHub issue or pull request URL directly into the prompt. VS Code automatically adds the item as a context attachment.

You can attach multiple items. The attachments are preserved in a draft and included when you send the request. Learn more about [starting an agent session in the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

With setting(chat.inlineAttachments.enabled) enabled (Experimental), you can preview GitHub items in your Chat view draft. Hover over a reference, or highlight it with the arrow keys, to see its title, status, and description. Select it or press kbstyle(Enter) while highlighted to open the item without sending the draft. Press kbstyle(Escape) to dismiss the preview.

## Reference content from the web

You can reference content from the web in your chat prompts, for example to get the latest API reference or code examples.

You can directly include a URL in your prompt to get information from that webpage, or use the #fetch tool to indicate that you want to retrieve content from the web. For example:

* "What are the highlights of the latest VS Code release #fetch"
* "Update the asp.net app to .net 9 #fetch https://learn.microsoft.com/en-us/aspnet/core/migration/80-90"

VS Code caches the content of the web page for a limited time to improve performance. If the content of the page changes, you can force a refresh by restarting VS Code. If the page cannot be reached, the cache will expire after a short time (approximately five minutes).

VS Code prompts for confirmation before accessing external URLs to protect your privacy and security. Learn more about [configuring URL auto-approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

Learn more about [using tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## @-mentions

Chat participants invoked with @name are deprecated and are not supported in the Copilot harness. They remain available for Local harness compatibility feature(local-harness).

Ask Copilot directly about your code, terminal output, or editor settings and attach the relevant context. For domain-specific integrations, use plugins with skills and MCP tools, or extension tools when editor context is required. See [Replace chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Vision

Chat supports vision capabilities, which means you can attach an image as context to your chat prompt and ask questions about it. For example, attach a screenshot of a block of code and ask to explain it, or attach a sketch of a UI and ask the agent to implement it.

Select a model that supports images to ask questions about visual content. Vision analyzes image input and doesn't generate image output. To generate an image or ask an image model to edit one, use [image generation](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md) in a Copilot harness session. To highlight details yourself before sending an image, mark up the attachment.

> [!TIP]
> You can drag and drop an image from a web browser onto the Chat view to add it as context.
