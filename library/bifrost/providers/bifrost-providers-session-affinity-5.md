---
title: "Session Affinity: Controls"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Session Affinity: Controls."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-session-affinity.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-4.md
  - by-subject/bifrost/providers/bifrost-providers-session-affinity-6.md
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Session Affinity: Controls.

## Controls

| Control | Header | Go SDK context key | Values |
| - | - | - | - |
| Session ID | x-bf-session-id | BifrostContextKeySessionID | Any string up to 255 runes. Falls back to coding-harness headers in the gateway. |
| Binding TTL | x-bf-session-ttl | BifrostContextKeySessionTTL | Duration string (30m, 2h) or seconds. Default one hour. |
| Affinity switch | x-bf-session-affinity | BifrostContextKeySessionAffinity | on, true, 1 (default) or off, false, 0. Applies to both levels. |

A request sent with the switch off is routed as if it had no session: it neither follows nor updates any binding. Any other value is ignored with a warning and the default applies. There is no stored default; the switch is per request.

> [!NOTE]
>
> Bindings live in Bifrost's KV store. The gateway always creates one, so nothing needs to be configured there. Go SDK users must set KVStore on BifrostConfig, otherwise affinity has nowhere to keep a binding and every request is routed as if it had no session. In an Enterprise cluster the KV store replicates, so a session can land on any node and still find its binding.

```bash Gateway theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  --header 'Content-Type: application/json' \
  --header 'x-bf-session-id: user-123-session-abc' \
  --header 'x-bf-session-ttl: 30m' \
  --data '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

```go Go SDK theme={null}
ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionID, "user-123-session-abc")
ctx = context.WithValue(ctx, schemas.BifrostContextKeySessionTTL, 30*time.Minute)
```

## Seeing what the session did

Every decision affinity makes is written to the request's routing trail under the session-affinity engine, and every decision also lists that engine among the routing engines used for the request, whether the session followed a binding or refused a stale one. A request that took no part, because it carries no session or asked not to follow one, lists no engine. In the logs explorer, filter by session ID to see one session's requests together, and by routing engine to find requests a session had a say in. The UI labels this engine Session; session-affinity is the identifier used in the API and in exported logs.
