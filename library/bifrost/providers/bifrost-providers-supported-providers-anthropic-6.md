---
title: "Anthropic: Parameter Mapping"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Anthropic: Parameter Mapping."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-7.md
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Anthropic: Parameter Mapping.

## Parameter Mapping

| Parameter | Transformation |
| - | - |
| max_output_tokens | Renamed to max_tokens |
| temperature, top_p | Direct pass-through |
| instructions | Becomes system message |
| tools | Schema restructured (see Chat Completions) |
| tool_choice | Type mapped (see Chat Completions) |
| parallel_tool_calls | false → tool_choice.disable_parallel_tool_use |
| reasoning | Mapped to thinking (see Reasoning / Thinking) |
| user | Wrapped in metadata.user_id |
| text | Converted to output_format |
| include | Via extra_params (Anthropic-specific) |
| stop | Via extra_params, renamed to stop_sequences |
| top_k | Via extra_params (Anthropic-specific) |
| truncation | Auto-set to "auto" for computer tools |

## Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway):

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "anthropic/claude-3-5-sonnet",
>     "input": "Hello, how are you?",
>     "top_k": 40
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Anthropic,
>     Model:    "claude-3-5-sonnet",
>     Input:    messages,
>     Params: &schemas.ResponsesParameters{
>         ExtraParams: map[string]interface{}{
>             "top_k": 40,
>         },
>     },
> })
> ```

## Cache Control

Cache directives can be added to instructions (system) and input messages to enable prompt caching:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/responses \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "anthropic/claude-3-5-sonnet",
>     "instructions": "You are a helpful assistant. This instruction is cached.",
>     "instructions_cache_control": {"type": "ephemeral"},
>     "input": [
>       {
>         "type": "text",
>         "text": "Answer this question",
>         "cache_control": {"type": "ephemeral"}
>       }
>     ]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ResponsesRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostResponsesRequest{
>     Provider: schemas.Anthropic,
>     Model:    "claude-3-5-sonnet",
>     Input: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleUser,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Text: schemas.Ptr("Answer this question"),
>                         CacheControl: &schemas.CacheControl{
>                             Type: schemas.Ptr("ephemeral"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
>     Params: &schemas.ResponsesParameters{
>         Instructions: schemas.Ptr("You are a helpful assistant. This instruction is cached."),
>         InstructionsCacheControl: &schemas.CacheControl{
>             Type: schemas.Ptr("ephemeral"),
>         },
>     },
> })
> ```

## Input & Instructions

* Input: String wrapped as user message or array converted to messages
* Instructions: Becomes system message (same extraction as Chat Completions)

## Tool Support

Supported types: function, computer_use_preview, web_search, mcp

Tool conversions same as Chat Completions with: MCP tools mapped to mcp_servers (server\_label → name, server\_url → url) and computer tools auto-set with truncation: "auto"

Cache control supported on instructions and input blocks (see Cache Control examples)
