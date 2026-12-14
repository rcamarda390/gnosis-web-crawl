---
title: "Resources and Prompts: Choosing what a server exposes"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/resources-and-prompts.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Resources and Prompts: Choosing what a server exposes."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-resources-and-prompts.md
---

# Resources and Prompts

> Source: https://docs.getbifrost.ai/mcp/resources-and-prompts.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Resources and Prompts: Choosing what a server exposes.

## Choosing what a server exposes

Each server exposes all of its prompts and resources by default. Use its allow-lists to expose fewer, or none.

> [tab] Web UI
>
> 1. Open MCP Servers and select the server.
> 2. Open the Prompts & Resources tab, which lists what the server offers.
> 3. Choose which prompts and resources to expose.
> 4. Save the server.
>
>    Prompts and resources tab on an MCP server

> [tab] config.json
>
> Set prompts_to_expose and resources_to_expose on a client_configs[] entry:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "docs",
>         "connection_type": "http",
>         "connection_string": "https://docs.example.com/mcp",
>         "prompts_to_expose": ["review"],
>         "resources_to_expose": ["file:///handbook.md", "notes://{id}"]
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | prompts_to_expose | string\[] | No | Prompts served through the gateway, by the server's own name (review, not docs-review). |
> | resources_to_expose | string\[] | No | Resource URIs and URI templates served through the gateway. |
>
> For both fields, ["*"] exposes everything and [] exposes nothing. Omitted, a new server exposes everything and an existing server keeps its stored list.

## Keeping lists up to date

Bifrost refreshes prompts and resources along with tools, on each server's [tool sync interval](by-subject/bifrost/mcp/bifrost-mcp-overview.md). A server with a persistent connection can also announce a change, and Bifrost picks it up straight away. See [Dynamic Tool Discovery](by-subject/bifrost/mcp/bifrost-mcp-overview.md).

To pick up a change immediately on any server, use Refresh tools on the server, which re-reads its prompts and resources too.

> [!NOTE]
>
> Resource subscriptions are not supported through the gateway. A client that wants the latest content of a resource reads it again.

## Logs and governance

Each prompt a client fetches and each resource it reads is recorded in MCP Logs, with the prompt name or resource URI in place of a tool name. Governance checks and accounts for reads as it does for tool calls, without the per-tool check.

Enterprise [guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) apply to tool calls only, not to prompts or resource reads.

## Next Steps

> [card] [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md)
>
> Connect MCP clients to Bifrost

> [card] [Virtual MCPs](by-subject/bifrost/mcp/bifrost-mcp-virtual-mcps.md)
>
> Bundle servers behind one endpoint

> [card] [Tool Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md)
>
> Control which tools and servers callers reach

> [card] [Connections](by-subject/bifrost/mcp/bifrost-mcp-connections.md)
>
> How connection modes affect updates
