---
title: "Bifrost MCP Server: What it serves"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/bifrost-mcp-server.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost MCP Server: What it serves."
relates_to:
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server.md
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server-2.md
  - by-subject/bifrost/features/bifrost-features-bifrost-mcp-server-4.md
---

# Bifrost MCP Server

> Source: https://docs.getbifrost.ai/features/bifrost-mcp-server.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost MCP Server: What it serves.

## What it serves

The server builds its tools from Bifrost's OpenAPI spec. Every operation becomes a tool, except:

* Deprecated operations.
* Operations a request-and-response tool cannot carry: login, logout and other session endpoints, the browser steps of OAuth flows, streams and WebSocket upgrades (such as /v1/realtime and Warp's chat stream), binary downloads, and the two MCP endpoints themselves.
* Routes this gateway does not serve. On Bifrost OSS that removes the Enterprise-only operations.
* Configuration changes, when writes are off. With Allow configuration changes through the Bifrost MCP off, every non-GET operation under /api is left out. Inference, batch and file routes stay available, since they are the caller's own requests rather than changes to the gateway.

Each tool carries MCP hints a client can use to decide what to confirm with the user:

| Tool | Hints |
| - | - |
| GET operations | Read-only |
| DELETE operations | Destructive |
| POST and PUT operations | Destructive only when the operation invalidates state, such as rotating a virtual key or resetting a configuration |
| /api operations | Closed world: they act on this gateway only |
| Inference, batch and file operations | Open world: they reach providers beyond the gateway |

A tool call always returns one complete answer. The stream argument is removed from inference tools, so a chat completion comes back whole rather than as a stream of chunks.

## Where the tools come from

By default the server reads the published OSS spec, https://getbifrost.ai/openapi-oss.json, when Bifrost starts. To use another copy, set OpenAPI URL under Settings → Client Settings, framework_config.openapi_url in PUT /api/config, or framework.pricing.openapi_url in config.json (bifrost.framework.pricing.openapiUrl on Helm). It takes an http(s) URL, or a path relative to the app directory.

> [!NOTE]
>
> Air-gapped installs: Bifrost cannot reach getbifrost.ai, so copy the spec into the app directory and set the OpenAPI URL to its relative path, such as openapi.json. Without it the server does not load, and /v1/mcp answers 503.

If the spec cannot be loaded when Bifrost starts, the server retries it in the background, at most once every 30 seconds as requests arrive, so a source that was briefly unreachable needs no restart. A save is different: saving a new OpenAPI URL rebuilds the tools, and if the new spec cannot be loaded, the previous tools stay in service and the new spec is tried again only on the next save or restart. See [pricing.openapi_url](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md) for how a save that also changes the Bifrost URL or the writes switch is applied.

## Troubleshooting

### 503: the Bifrost MCP needs bifrost\_url set

Cause: The Bifrost URL is not set.
Fix: Set it as described in Set it up.

### 503: the Bifrost MCP spec is unavailable

Cause: The spec has not loaded yet, or its source cannot be reached. The gateway log has a [Bifrost MCP] warning with the reason.
Fix: Wait for the background retry, or point the OpenAPI URL at a reachable copy (see Where the tools come from).

### 401: /v1/mcp takes a management credential

Cause: The request carried only a virtual key, or no credential.
Fix: Send a management credential in Authorization (or the setup token), and put the virtual key in x-bf-vk if you need it for inference tools.

### 405 on GET /v1/mcp

Cause: The client tried to open a server-sent events stream. /v1/mcp does not offer one and answers every message over POST.
Fix: None needed. MCP clients fall back to POST on their own.

### Configuration tools are missing from the tool list

Cause: Allow configuration changes through the Bifrost MCP is off, so non-GET /api operations are left out.
Fix: Turn it on under Settings → Security, or set client.bifrost_mcp_allow_writes to true.

### Links in tool results point at the wrong address

Cause: The Bifrost URL does not match the address clients use, often because it is missing the base path.
Fix: Set it to the full public URL, including server.base_path.
