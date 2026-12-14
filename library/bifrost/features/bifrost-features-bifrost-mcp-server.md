---
title: "Bifrost MCP Server"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/bifrost-mcp-server.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost MCP Server."
relates_to:
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server-2.md
---

# Bifrost MCP Server

> Source: https://docs.getbifrost.ai/features/bifrost-mcp-server.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost MCP Server.

> Connect an MCP client such as Claude Code or Cursor to /v1/mcp and use Bifrost's own HTTP API as tools: read and change the gateway's configuration, query logs, and make inference calls.

## Overview

The Bifrost MCP server at /v1/mcp turns Bifrost's own HTTP API into MCP tools. Connect an agent such as Claude Code or Cursor to it, and the agent can do what an API client can: list providers and virtual keys, read logs, change configuration, or send a chat completion through the gateway.

* One tool per API operation. Each tool is named after the operation's operationId, for example getConfig, listVirtualKeys, createVirtualKey or createChatCompletion, and takes that operation's parameters and body.
* Your credential, your permissions. Every tool call runs as the caller, through the same authentication as a direct API request. The server grants nothing the credential does not already allow.
* Writes are a switch. Configuration changes can be turned off as a whole, leaving a read-only management server that still serves inference.

Bifrost has three MCP endpoints, and they do different things:

| Endpoint | What it serves |
| - | - |
| /v1/mcp | Bifrost's own HTTP API as tools (this page) |
| [/mcp](by-subject/bifrost/mcp/bifrost-mcp-overview.md) | The tools of the MCP servers you connect to Bifrost, filtered per virtual key |
| [/v1/mcp/tool/execute](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) | A plain HTTP endpoint that runs one tool from your connected MCP servers |

## Set it up

The server needs one setting: the Bifrost URL, the address clients use to reach the gateway. Until it is set, /v1/mcp answers 503.

Bifrost makes every tool call through that address rather than through the Host header the client sent, which the client controls. Links and redirects the API builds then point at your real public URL.

* Include the base path. If Bifrost is served under a prefix with server.base_path, the Bifrost URL must include it, for example https://bifrost.example.com/bifrost.
* Format. An absolute http or https URL, with no username, query string or fragment.

> [tab] Web UI
>
> 1. Open Settings → Client Settings.
>
> 2. Enter the gateway's public address in Bifrost URL, then save. OpenAPI URL, below it, is only needed for air-gapped installs (see Where the tools come from).
>
>    Bifrost URL and OpenAPI URL fields in Client Settings
>
> 3. To turn off configuration changes through the server, open Settings → Security and switch off Allow configuration changes through the Bifrost MCP. It is on by default.
>
>    Allow configuration changes through the Bifrost MCP switch in Security settings

> [tab] API
>
> [PUT /api/config](https://docs.getbifrost.ai/api-reference/configuration/update-configuration) saves the client_config you send, so read the current one, change the two fields, and send it back whole:
>
> ```bash theme={null}
> curl -s -u admin:your-password http://localhost:8080/api/config \
>   | jq '{client_config: (.client_config + {bifrost_url: "https://bifrost.example.com", bifrost_mcp_allow_writes: true})}' \
>   | curl -X PUT http://localhost:8080/api/config \
>       -u admin:your-password \
>       -H "Content-Type: application/json" -d @-
> ```
>
> Sending an empty bifrost_url clears it, which turns the server off.

## Set it up (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "bifrost_url": "https://bifrost.example.com",
>     "bifrost_mcp_allow_writes": true
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | client.bifrost_url | string or secret reference | Yes, for /v1/mcp | The gateway's public base URL, including any base path. Accepts env.MY_VAR and vault references |
> | client.bifrost_mcp_allow_writes | boolean | No (default true) | Whether the server offers configuration changes as tools. See What it serves |
>
> On Helm, set bifrost.client.bifrostUrl and bifrost.client.bifrostMcpAllowWrites.
