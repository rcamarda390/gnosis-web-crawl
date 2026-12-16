---
title: "Request Options: Session Stickiness (Session ID) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Session Stickiness (Session ID) (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-7.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Session Stickiness (Session ID) (cont. 2).

## Session Stickiness (Session ID) (cont. 2)

| Header | Sent by |
| - | - |
| x-claude-code-session-id | Claude Code, and tools that run it (for example Conductor) |
| x-session-affinity | OpenCode |
| x-session-id | OpenCode (alongside the above), and clients using the generic convention |
| session-id | Codex CLI |
| session_id | Codex CLI, builds predating its dashed-header rename |
| thread-id | Codex CLI thread, used only when no session header is sent |
| conversation_id | Codex CLI, builds predating its dashed-header rename |

The list is ordered: the first non-empty header whose value is at most 255 runes wins, so a blank or over-long header is skipped and the next one is tried.

An explicit x-bf-session-id always overrides all of them, so you can group requests your own way regardless of what the client sends. It also decides the outcome when it is unusable: a request that sends an x-bf-session-id longer than 255 runes gets no session at all rather than falling back to a harness header, because silently grouping it under a session you did not ask for is worse than leaving it ungrouped.

Claude Code documents x-claude-code-session-id in its [gateway protocol reference](https://code.claude.com/docs/en/llm-gateway-protocol#request-headers), where it is listed as a header a gateway may consume for attribution rather than forward upstream. Subagent requests carry the same session ID as their parent, so an agent run with parallel subagents stays on one key.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-session-id: user-123-session-abc' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

## Session Stickiness (Session ID) (cont. 3)

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionID, "user-123-session-abc")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Session TTL

Context Key: BifrostContextKeySessionTTL
Header: x-bf-session-ttl
Type: time.Duration (header value: duration string like "30m" or "1h", or seconds as integer)
Required: No

Optional. Controls how long the session bindings are kept. If not set, Bifrost uses 1 hour. The TTL is refreshed by each served request so active sessions do not expire.

Accepts duration strings ("30s", "5m", "1h") or plain numbers (treated as seconds).

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-session-id: user-123-session-abc' \
> --header 'x-bf-session-ttl: 30m' \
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
> ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionID, "user-123-session-abc")
> ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionTTL, 30*time.Minute)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```
