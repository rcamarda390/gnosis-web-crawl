---
title: "OpenAPI Servers"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/openapi-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAPI Servers."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-2.md
---

# OpenAPI Servers

> Source: https://docs.getbifrost.ai/mcp/openapi-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAPI Servers.

> Turn any REST API that has an OpenAPI or Swagger document into MCP tools, without writing an MCP server.

## Overview

> [!NOTE]
>
> Generating MCP servers from OpenAPI specs is in beta.

Most APIs you want an agent to use have an OpenAPI (or Swagger) document but no MCP server. Choose Generate from an OpenAPI spec as the server source (connection_type: "openapi" in the API and config.json) and Bifrost builds the MCP server for you: paste the document, pick the operations, and each one Bifrost can call becomes a tool (operations it cannot express as tool arguments, such as multipart uploads, are listed as unsupported with the reason). Tool calls are sent to the API as ordinary HTTP requests, with the credentials you configure.

The result is a regular MCP client in Bifrost. Everything that applies to other servers applies here too: tool filtering and auto-execute, pricing, virtual-key access, [code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md), the hosted /mcp/<slug> endpoint, and tool sync.

> [!NOTE]
>
> Supported documents: Swagger 2.0, OpenAPI 3.0, 3.1 and 3.2, as JSON or YAML, up to 32 MiB by default. Raise or lower the limit with Max OpenAPI Spec Size under Settings > MCP Gateway, or client.mcp_openapi_max_spec_mb in config.json. Newer 3.x minor versions are parsed as 3.2 with a warning.

## How operations become tools

| Document | Tool |
| - | - |
| operationId | Tool name, sanitized to letters, digits and underscores (list-pets.v2 → list_pets_v2). Operations without one are named <method>_<path> (get_pets_by_petId). Duplicates get a numeric suffix. The gateway exposes the tool as <server>-<tool>. |
| summary and description | Tool description, followed by METHOD /path. |
| Path, query, header and cookie parameters | Top-level properties of the tool's input schema, each annotated with its location and encoded in its declared style (form, deepObject, label, matrix, ...). Header parameters named Accept, Content-Type or Authorization are ignored, as OpenAPI specifies; credentials come from the server's configuration, not from the model. |
| Request body (JSON, including +json types, application/x-www-form-urlencoded, text/plain) | Object bodies with named properties are flattened into top-level properties. An object that allows extra keys (additionalProperties), has no named properties, carries a oneOf/anyOf or may be null as a whole, and any array, primitive or text/plain body, becomes one body property. A parameter that collides with a body property is suffixed __query, __path, and so on (with _2, _3 if that name is taken too). The body is sent with its declared media type. |
| HTTP method | MCP annotations: GET/HEAD/QUERY are read-only and idempotent, PUT idempotent, DELETE destructive, POST/PATCH destructive and non-idempotent. |
| Response | Returned to the model as text (JSON and other textual bodies verbatim, capped at 64 KiB by default). Non-2xx responses are returned as tool errors with the status and body. |

Schemas are normalized to the dialect model providers accept: 3.1 type: [..., "null"] becomes nullable, allOf of objects is merged, readOnly properties are dropped from inputs, and keywords such as xml, externalDocs, discriminator and examples are removed.

## What is not exposed

These operations are listed in the preview with a reason instead of becoming tools:

* multipart/form-data, application/octet-stream and other binary request bodies (file uploads).
* Streaming request bodies (OpenAPI 3.2 itemSchema: text/event-stream, application/jsonl, application/json-seq).
* Operations that reference schemas in other files (external $ref).
* Deprecated operations, unless include_deprecated is set.

Security schemes of type oauth2, openIdConnect and mutualTLS cannot be satisfied from the gateway; operations that only accept them are still exposed and are called with the static headers you configure.
