---
title: "Tool Execution: Auth failure recovery"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Execution: Auth failure recovery."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution-3.md
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Execution: Auth failure recovery.

## Auth failure recovery

> [!NOTE]
>
> Inline auth-failure retry is available in Bifrost v2.0.0 and above.

When a tool call reaches the upstream MCP server but comes back with a clean auth rejection (401/403), Bifrost reacts on the spot instead of waiting for the health monitor:

* Per-user clients (per_user_oauth, per_user_headers, token_exchange): Bifrost force-refreshes the caller's credential (refreshes the per-user OAuth token, or discards the exchanged token and exchanges again), re-acquires a connection, and retries the same call inline, exactly once. If the retry succeeds, the caller just sees a normal success. Per-user header values have nothing to refresh; a rejected value needs a new submission.
* Shared clients (oauth, headers): Bifrost immediately force-refreshes the credential and starts reconnecting in the background. The failing call waits briefly for that reconnect (capped by its own deadline) and retries once on the healed connection; the caller usually sees a normal success. If the reconnect doesn't finish in time, the original error surfaces and later calls succeed once the background reconnect completes.
* Safety opt-out: a tool that is not read-only and is destructive and not idempotent is never retried. A tool with no annotations counts as destructive and not idempotent, matching the MCP spec defaults. The original error always surfaces so a side effect cannot run twice. Bifrost still refreshes a per-user client's credential, or reconnects a shared client, in the background, so later calls use a fresh credential once that succeeds.

Only the upstream's own HTTP rejection counts. An error the tool itself returns, as a JSON-RPC error or an isError result, is passed back to the caller as it is, even when its text says 401 or "forbidden", and the connection is left alone.

## Auth failure recovery (cont. 1)

This applies to POST /v1/mcp/tool/execute, [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) tool calls, and tool calls over the [MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md) alike.

## Copy-Pastable Responses

Tool execution responses are designed to be directly appended to your conversation history:

```go theme={null}
// Tool result is already in the correct format
toolResult, _ := client.ExecuteChatMCPTool(ctx, toolCall)

// Just append it directly
history = append(history, *toolResult)
```

The response includes:

* Correct role field ("tool")
* Matching tool_call_id for correlation
* Properly formatted content

## Next Steps

> [card] [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
>
> Enable autonomous tool execution with auto-approval

> [card] [Tool Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md)
>
> Control which tools are available per request
