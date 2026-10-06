---
title: "Session Affinity"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/session-affinity.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Session Affinity."
relates_to: ["bifrost-providers-session-affinity-2"]
---

# Session Affinity

> Source: https://docs.getbifrost.ai/providers/session-affinity.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Session Affinity.

> Keep a conversation on the provider and key that served it before, so multi-turn sessions and agent runs keep hitting the same provider prompt cache and rate-limit bucket, whatever routing engine picked the provider.

Session affinity, also called session stickiness, keeps a session on what served it before. A session is a conversation, an agent run, or any group of requests that share a session ID. Routing still decides which providers and keys a request may use; the session only decides which of them is tried first.

It runs for every request that carries a session ID and works with every routing engine: routing rules, virtual key load balancing, the model catalog, and Adaptive Load Balancing. Coding harnesses such as Claude Code, Codex CLI, and OpenCode get it with no configuration, because Bifrost adopts the session header they already send.

## Why it matters

* **Provider prompt caches** are per provider, and usually per API key or organization. A conversation that hops between OpenAI and Azure, or between two OpenAI keys, misses the cache it warmed a turn ago.
* **Rate-limit buckets** are per key. A session that stays on one key uses one bucket predictably instead of spreading across several.
* **Consistency** across a run: the same provider serves every turn, so tool behaviour and response style do not drift mid-conversation.

Affinity does not create or manage provider caches. It makes sure a session keeps landing where its cache lives.

## What counts as a session

| Source | How the session ID is set |
| - | - |
| Explicit header | `x-bf-session-id` on the request. Always wins when present. |
| Coding harness headers | When `x-bf-session-id` is absent, the first non-empty harness session header is adopted. See the [header list](/providers/request-options#session-stickiness-session-id) for the full priority order. |
| Go SDK | `BifrostContextKeySessionID` on the request context. |

A session ID may be at most 255 runes. An explicit `x-bf-session-id` that is longer gives the request no session at all rather than falling back to a harness header, because grouping requests under a session the caller did not ask for is worse than leaving them ungrouped.

Bindings are scoped to who the request is attributed to: the virtual key and the user behind it, as resolved by governance, plus the session ID. The same session ID under two different virtual keys is two independent sessions. A request with no virtual key and no user is scoped by its session ID alone.

<Tip>
  Claude Code subagents send the same session ID as their parent, so an agent run with parallel subagents stays on one provider and one key.
</Tip>
