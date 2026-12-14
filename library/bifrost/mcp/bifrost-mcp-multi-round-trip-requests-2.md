---
title: "Multi Round-Trip Requests: Requirements"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multi Round-Trip Requests: Requirements."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests.md
  - by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests-3.md
---

# Multi Round-Trip Requests

> Source: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multi Round-Trip Requests: Requirements.

## Requirements

Questions are passed on when both sides of the call are on MCP 2026-07-28:

* The MCP client connects to Bifrost's gateway on 2026-07-28, at /mcp, a server's own /mcp/<slug> endpoint or a [Virtual MCP](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md) (under a server.base_path, /<prefix>/mcp), and declares the kinds of questions it can answer.
* The MCP server is connected on 2026-07-28. A server connected on an earlier version asks its questions in a way Bifrost can't pass on, so its tool fails with an error instead. SSE servers can't use 2026-07-28, so connect the server over HTTP or STDIO.

Bifrost connects to each server on the newest version both support, up to the max protocol version. New installs use auto, the newest version. Deployments upgraded with existing MCP servers stay on 2025-06-18 until you change it.

> [tab] Web UI
>
> 1. Open MCP Servers and then MCP Settings.
> 2. Set Max Protocol Version to Auto (latest).
> 3. Save. Bifrost reconnects the affected servers without a restart.

> [tab] config.json
>
> Set the global max_protocol_version to auto, or set it on one server with max_protocol_version on its client_configs[] entry:
>
> ```json theme={null}
> {
>   "mcp": {
>     "max_protocol_version": "auto",
>     "client_configs": [
>       {
>         "name": "deploy",
>         "connection_type": "http",
>         "connection_string": "https://deploy.example.com/mcp",
>         "tools_to_execute": ["*"],
>         "max_protocol_version": "auto"
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | max_protocol_version | string | No | auto, 2026-07-28, 2025-11-25 or 2025-06-18. auto means the newest version Bifrost supports. |

See [Max Protocol Version](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) for the defaults and every way to set it.

## Where questions can't be passed on

Some callers have no user to ask. A tool that asks a question fails on these paths, with an error that names the server and what it asked for:

* MCP clients on an earlier MCP version, or that don't support the kind of question asked
* Chat completions and the Responses API, when Bifrost runs the tool in [agent mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
* [Tool execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) through /v1/mcp/tool/execute
* [Code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)
* Prompts and resource reads, through any path

When the server asks the user to open a link, such as connecting an account, the error includes the link. Complete the step and call the tool again.

When the server asks only to retry later, Bifrost retries the call itself, straight away, and fails after three attempts.

## Logs

Every round of a call is its own entry in MCP Logs:

* A round that asked a question has the status Needs input, and shows what the server asked under Input requested.
* The retry shows the client's answers under Answered, and the final result.
* A round that asked to retry later is marked Retry later.

The rounds of one call share a round trip ID. Open any of them and select the Rounds tab to see every round of the call, or filter the logs by Round trip ID. An entry that is still waiting for an answer refreshes while you view it.

What the server asked and what the client answered are recorded only when content logging is on. The Needs input status and the round trip ID are always recorded. See [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md).

MCP log entries for the rounds of one call
