---
title: "Routing Rules: Interaction with Load Balancing"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Interaction with Load Balancing."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-7.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-9.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Interaction with Load Balancing.

## Interaction with Load Balancing

Routing rules determine provider BEFORE adaptive load balancing runs:

```
1. Routing Rules evaluate first → determine provider (if matched)
   OR
2. Governance selects provider (if no routing rule matched)
   ↓
3. Load Balancing Level 1 (Enterprise) → keeps the chosen provider as primary; appends healthy fallbacks only with the append-fallbacks-to-pinned toggle on, and moves a provider failing for the model only with the re-route toggle on (both off by default)
4. Load Balancing Level 2 → key selection (performance-based within selected provider)
```

Key Insight: Load balancing Level 2 (key selection) always runs regardless of whether the provider was determined by routing rules or governance. This means you get automatic key-level optimization in all cases.

## Fallback Chain

Routing rules can define fallbacks that flow into load balancing:

```json theme={null}
{
  "provider": "openai",
  "fallbacks": ["azure/gpt-4o", "groq/gpt-3.5-turbo"]
}
```

If OpenAI fails:

1. Level 2 load balancing evaluates Azure keys
2. If all Azure keys fail, tries Groq

A fallback can pin its own provider key, which skips load balancing for that attempt:

```json theme={null}
{
  "provider": "openai",
  "fallbacks": [
    "azure/gpt-4o",
    { "provider": "vertex", "model": "gemini-2.5-pro", "key_id": "8f3c1d2e-..." }
  ]
}
```

Each attempt is pinned independently, so an unpinned fallback later in the chain still load balances normally. If the pinned key is not in that provider's pool, the attempt is skipped and the chain moves to the next entry.

A pin stays with its provider when [session affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md) reorders the chain. A session that moves the primary to another provider carries the target's pin onto that provider's fallback entry, and a fallback the session promotes brings its own pin to the primary attempt.

## Fallback Chain (cont. 1)

A target's key_id outranks the caller's own key pins: when a rule pins the key, x-bf-api-key-id and x-bf-api-key do not apply to the primary attempt. Without a target key_id, the caller's pin applies only to the first provider, its retries included: the rule's target, or the provider [session affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md) moved the request to, and that attempt fails key selection when its provider does not hold the key. The pin itself never moves the request to another provider, and a pin on the target's own key keeps the session from moving it (see [API Key Selection](by-subject/bifrost/providers/bifrost-providers-request-options.md)). A caller's [direct key](by-subject/bifrost/providers/bifrost-providers-request-options.md) outranks both, since it bypasses the key pool: the attempt on the first provider uses the caller's key, not the pinned one. Fallbacks run on their configured keys, their own pins included.

## Time to First Token (TTFT) Cutoff

A provider can accept a streaming request and then stall before it sends any output. Set ttft_timeout_ms on a rule to cap that wait. When the rule matches a streaming request, each attempt that still has a fallback after it gets this deadline. If an attempt has not produced its first token in time, Bifrost closes its connection and moves to the next fallback. The client never sees the slow attempt: nothing is streamed to it until the first token arrives.

```json theme={null}
{
  "governance": {
    "routing_rules": [
      {
        "id": "fast-gpt",
        "name": "Fast GPT",
        "cel_expression": "model == 'gpt-4o'",
        "targets": [{ "provider": "openai", "model": "gpt-4o", "weight": 1 }],
        "fallbacks": ["azure/gpt-4o", "bedrock/openai.gpt-oss-120b-1:0"],
        "ttft_timeout_ms": 1500
      }
    ]
  }
}
```

Or through the API (0 clears the value on update):

```bash theme={null}
curl -X PUT http://localhost:8080/api/routing/rules/{rule_id} \
  -H "Content-Type: application/json" \
  -d '{"ttft_timeout_ms": 1500}'
```

How the cutoff behaves:
