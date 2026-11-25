---
title: "Diagnose prompt caching with the Cache Explorer"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/cache-explorer.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Diagnose prompt caching with the Cache Explorer."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer-2.md
---

# Diagnose prompt caching with the Cache Explorer

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/cache-explorer.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Diagnose prompt caching with the Cache Explorer.

Some language model providers can reuse an unchanged prefix from an earlier request instead of processing those input tokens again. The Cache Explorer compares consecutive model requests in a chat session to help you investigate whether changes to that prefix contribute to higher latency or token usage.

Use the Cache Explorer after the Agent Debug Logs Summary view reports low cache reuse together with unexpected duration or input token usage. For general agent failures, missing context, or tool errors, start with [Debug chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md).

## Understand prompt caching

Prompt caching is provider and model dependent. When it is supported, the provider might reuse the beginning of a request that matches cached content. A change early in the request can reduce how much of that prefix is reusable.

The Cache Explorer shows a diff between consecutive requests and identifies their first divergence. The diff helps explain a reported cache metric, but it does not prove how the model provider processed or billed the request.

> [!IMPORTANT]
> Do not remove necessary instructions, tools, or context only to increase cache reuse. Response quality and task correctness take priority over the cache metric.

## Before you start

To make the comparison useful:

* Use a session with at least two model requests.
* Open the Agent Debug Logs Summary view and confirm that cache reuse is low for a request that also has unexpected duration or input token usage.
* Compare requests from the same session. Keep the model and task comparable when you verify a change.

If the Summary view does not report cache information, the selected model or provider might not expose it. Use the Logs view to investigate request duration, errors, and tool calls instead.

## Open the Cache Explorer

1. Open the Agent Debug Logs panel by selecting the ellipsis (...) menu in the Chat view and selecting Show Agent Debug Logs.
1. Select the session description in the breadcrumb to open the Summary view.
1. Select Cache Explorer.

Screenshot showing the Cache Explorer view in Agent Logs, with a side-by-side diff of two model requests.

## Read the comparison

The side panel lists model turns grouped by user request. Each turn can show the cache hit percentage, duration, model name, and timestamp. Select a turn to compare its request with the preceding request.

The main area contains:

* Cache performance: The reported cache percentage and the number of reused input tokens.
* Prompt signature: A summary of request components, such as system instructions, tool definitions, and messages. The first divergence marks where the consecutive requests stop matching.
* Components: Expandable text diffs for the request components.

If a turn has no preceding model request, there is no consecutive request for the Cache Explorer to compare.

## Investigate a cache miss

1. Select a turn with low reported cache reuse and unexpected duration or input token usage.
1. Find the first divergence in the prompt signature.
1. Expand that component and identify what changed.
1. Decide whether the change was necessary and under your control.
1. Make one justified adjustment.
1. Start a new session with the adjusted configuration and repeat the same two-request sequence.
1. Compare the second request's cache metric, duration, input token usage, and response quality. Keep the adjustment only if the overall result improves.

For example, suppose the first divergence is in the tool definitions because you enabled an MCP server between turns. If the server is required for the task, keep it and accept the lower reuse. If it is not required, choose your tools before starting a new session and repeat the same two-request sequence. A change in the diff is evidence about the request structure, not proof that caching caused all observed latency.
