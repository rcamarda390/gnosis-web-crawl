---
title: "Debug chat interactions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug chat interactions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view-2.md
---

# Debug chat interactions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug chat interactions.

When an agent behaves unexpectedly, inspect the evidence from the affected chat session before changing your prompt or configuration. This article helps you select a diagnostic view, trace what happened, and verify whether a change resolves the issue.

## Choose a diagnostic tool

VS Code provides complementary tools for different questions:

| Question | Tool |
|----------|------|
| What happened, and in what order? | Use the Logs view in the Agent Debug Logs panel. |
| How long did the session take, how many tokens did it use, and were there errors? | Use the Summary view. |
| How did agents and subagents interact? | Use the Agent flow chart view. |
| What prompt, context, and tools were sent to the model? | Use the Chat Debug view. |
| Did changes between requests reduce reported cache reuse? | Use the [Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md). |
| Can the AI summarize the captured events for me? | Attach debug events to chat or use /troubleshoot. |

For account, connectivity, or feature-availability problems, start with [Troubleshoot AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) instead.

## Before you start

> [!NOTE]
> The Agent Debug Logs panel is in Preview.

Prepare logging before you reproduce the issue:

* Enable the experimental setting(chat.agentHost.agentDebugLog.enabled) setting before the activity that you want to inspect. It captures events for sessions managed by the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), whether you use the Chat view or Agents window.
* Reproduce the issue and note the affected session. Capture is not retroactive.

> [!NOTE]
> For Local harness sessions: feature(local-harness) Enable the experimental setting(github.copilot.chat.agentDebugLog.fileLogging.enabled) setting instead. Reload the editor window before you use /troubleshoot.

> [!CAUTION]
> Debug views and exported logs can contain prompts, source code, file paths, tool inputs and outputs, and other sensitive data. Review this content before sharing it, and never include credentials or secrets.

## The AI ignores workspace files

If the response is generic or does not use the expected code:

1. Open the Chat Debug view and inspect the Context section for the affected request.
1. If a file is absent, confirm that you opened the correct workspace and that [workspace indexing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) is available.
1. Add the relevant file or code as explicit [chat context](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md), and then repeat the request.
1. Reopen the Chat Debug view and verify that the expected context is present.

## An MCP tool is not being invoked

If the model does not call an expected tool:

1. Run MCP: List Servers from the Command Palette and verify that the server is running.
1. Open the Chat Debug view and check whether the tool appears in the available tool definitions.
1. If the tool is absent, [troubleshoot the MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).
1. If the tool is available, check the Agent Debug Logs for tool calls and errors.
1. State the tool name and the action it should perform in your prompt, and then repeat the request.

## The AI response is incomplete

If a response stops early or omits part of the task:

1. Check the Agent Debug Logs for model request errors and token usage.
1. Check the Response and Tool responses sections in the Chat Debug view to determine whether the model response or a tool result is incomplete.
1. If the conversation contains unrelated or outdated context, use /compact or start a new session and repeat the request.
1. If the logs show an error, include that error when you [report the issue](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).
