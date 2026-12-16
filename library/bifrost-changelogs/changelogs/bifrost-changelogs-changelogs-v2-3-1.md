---
title: "v2.3.1"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.1."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-1-2.md
---

# v2.3.1

> Source: https://docs.getbifrost.ai/changelogs/v2.3.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.1.

> v2.3.1 changelog - 2026-10-19

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.3.1
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.3.1
> docker run -p 8080:8080 maximhq/bifrost:v2.3.1
> ```

Bifrost(HTTP)

2.3.1

## ✨ Features

* OpenAPI MCP Servers - New openapi MCP connection type. Bifrost turns an OpenAPI or Swagger document (inline spec, config.json-only spec_file, or spec_url, capped at 5 MiB) into an in-process MCP server where each operation is a tool that calls the upstream API, with security_credentials per security scheme, an optional base_url, include_deprecated and max_response_bytes. Configure it in config.json, the MCP management API, or the new OpenAPI option in the New MCP Server sheet, which can also replace the document later. Go SDK users opt in with MCPConfig.InProcessServerFactory
* Gateway Tool Search - Requests that defer tools with defer_loading on a model with no tool search of its own (Gemini, older GPT, Bedrock non-Claude) no longer get every tool loaded up front or a rejection. The deferred tools sit behind a bifrost_tool_search function that Bifrost resolves in the gateway (select: or BM25, at most 3 model calls per request), on both non-streaming and streaming Responses requests
* Passthrough Logs as Conversations - With content logging on, passthrough calls (/openai_passthrough, /anthropic_passthrough, /genai_passthrough, ...) are parsed into the same fields as typed requests: chat, Responses, Anthropic messages, Gemini, embeddings, speech, transcription and images. Streamed responses are rebuilt from the recorded SSE, and multipart uploads are logged as a form summary. Rows are stored under their inferred request type with an is_passthrough flag, count in per-type filters, render as a conversation in the log sheet, and keep the raw bodies alongside
* Extra Fields as Response Headers - New client.extra_fields_placement setting: body (default, unchanged behaviour) or headers. With headers, inference responses drop the extra_fields object from the body and send it as x-bifrost-* response headers on native and integration routes, unary and streaming. Set it in Client Settings, the config API or config.json
