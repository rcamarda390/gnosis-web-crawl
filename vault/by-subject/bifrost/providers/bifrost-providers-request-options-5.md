---
title: "Request Options: Session Stickiness (Session ID) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/request-options.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Request Options: Session Stickiness (Session ID) (cont. 1)."
relates_to: ["bifrost-providers-request-options", "bifrost-providers-request-options-4", "bifrost-providers-request-options-6"]
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/request-options.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Request Options: Session Stickiness (Session ID) (cont. 1).

## Session Stickiness (Session ID) (cont. 1)

The [Session Affinity](/providers/session-affinity) guide covers the full lifecycle of a binding, how affinity composes with each routing engine, and the health checks Bifrost Enterprise runs before following one.

**Coding Harness Headers:**

<Info>Coding-harness session header fallback is available in **Bifrost v2.0.0 and above**.</Info>

Coding harnesses already send a session identifier on every request under their own header name. When `x-bf-session-id` is absent, Bifrost adopts the first of these it finds, so pointing a harness at Bifrost gives you session stickiness and session-grouped traces with no configuration:

| Header | Sent by |
| - | - |
| `x-claude-code-session-id` | Claude Code, and tools that run it (for example Conductor) |
| `x-session-affinity` | OpenCode |
| `x-session-id` | OpenCode (alongside the above), and clients using the generic convention |
| `session-id` | Codex CLI |
| `session_id` | Codex CLI, builds predating its dashed-header rename |
| `thread-id` | Codex CLI thread, used only when no session header is sent |
| `conversation_id` | Codex CLI, builds predating its dashed-header rename |

The list is ordered: the first non-empty header whose value is at most 255 runes wins, so a blank or over-long header is skipped and the next one is tried.

An explicit `x-bf-session-id` always overrides all of them, so you can group requests your own way regardless of what the client sends. It also decides the outcome when it is unusable: a request that sends an `x-bf-session-id` longer than 255 runes gets no session at all rather than falling back to a harness header, because silently grouping it under a session you did not ask for is worse than leaving it ungrouped.

## Session Stickiness (Session ID) (cont. 2)

Claude Code documents `x-claude-code-session-id` in its [gateway protocol reference](https://code.claude.com/docs/en/llm-gateway-protocol#request-headers), where it is listed as a header a gateway may consume for attribution rather than forward upstream. Subagent requests carry the same session ID as their parent, so an agent run with parallel subagents stays on one key.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-session-id: user-123-session-abc' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionID, "user-123-session-abc")

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model: "gpt-4o-mini",
    Input: messages,
    })

    ```
  </Tab>
</Tabs>
