---
title: "Use chat in VS Code: Get better responses"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/chat/chat-overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use chat in VS Code: Get better responses."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview-5.md
---

# Use chat in VS Code

> Source: https://code.visualstudio.com/docs/chat/chat-overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use chat in VS Code: Get better responses.

## Get better responses

Chat provides several ways to improve the quality and relevance of AI responses:

* Write effective prompts: be specific about what you want, reference relevant files and symbols, and use / commands for common tasks. Get inspired by [prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md) or review the full [prompt engineering guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md).

* Customize the AI: tailor the AI's behavior to your project by adding [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md), creating reusable [prompt files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md), or building [custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) for specialized workflows. For example, create a "Code Reviewer" agent that provides feedback on code quality and adherence to your team's coding standards.

* Extend with tools: connect [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) or install extensions that contribute tools to give the agent access to external services, databases, or APIs.

For more information, see [Customize agent behavior in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Troubleshoot chat interactions

Use [Agent Logs and the Chat Debug view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to inspect what happens when you send a prompt. Agent Logs shows a chronological event log of tool calls, LLM requests, and prompt file discovery. The Chat Debug view shows the raw system prompt, user prompt, context, and tool payloads for each interaction. These tools are useful for understanding why the AI responded in a certain way or for troubleshooting unexpected results.

## Support

Support for GitHub Copilot Chat is provided by GitHub and can be reached at <https://support.github.com>.

To learn more about Copilot's security, privacy, compliance, and transparency, see the [GitHub Copilot Trust Center FAQ](https://copilot.github.trust.page/faq).

## Related resources

* [Create and manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)

* [Choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md)

* [Prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md)
