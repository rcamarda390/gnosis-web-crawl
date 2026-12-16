---
title: "Request Options: Cache Type"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Cache Type."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-14.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-16.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Cache Type.

## Cache Type

Context Key: semanticcache.CacheTypeKey
Header: x-bf-cache-type
Type: semanticcache.CacheType (string)
Required: No

Specify the cache type for this request.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-cache-type: semantic' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, semanticcache.CacheTypeKey, semanticcache.CacheTypeSemantic)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Cache No Store

Context Key: semanticcache.CacheNoStoreKey
Header: x-bf-cache-no-store
Type: bool (header value: "true")
Required: No

Prevent caching of this request/response.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-cache-no-store: true' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, semanticcache.CacheNoStoreKey, true)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## MCP (Model Context Protocol) Options

These options control MCP client and tool filtering.

## Include Clients

Context Key: mcp-include-clients
Header: x-bf-mcp-include-clients
Type: []string (comma-separated values)
Required: No

Filter MCP clients to include only the specified ones.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-mcp-include-clients: client1,client2' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKey("mcp-include-clients"), []string{"client1", "client2"})
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Include Tools

Context Key: mcp-include-tools
Header: x-bf-mcp-include-tools
Type: []string (comma-separated values)
Required: No

Filter MCP tools to include only the specified ones. Values must use the clientName-toolName format (e.g. gmail-send_email). Use clientName-* to include all tools from a client.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-mcp-include-tools: gmail-send_email,filesystem-read_file' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKey("mcp-include-tools"), []string{"gmail-send_email", "filesystem-read_file"})
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Maxim Observability Options

These options enable Maxim observability integration and tag propagation.
