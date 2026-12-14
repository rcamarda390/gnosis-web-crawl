---
title: "Routing Rules: Routing Stops Working After a Downgrade (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Routing Stops Working After a Downgrade (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-11.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Routing Stops Working After a Downgrade (cont. 1).

## Routing Stops Working After a Downgrade (cont. 1)

> [tab] PostgreSQL
>
> ```sql theme={null}
> UPDATE routing_rules
> SET fallbacks = (
>   SELECT jsonb_agg(
>     CASE jsonb_typeof(e.value)
>       WHEN 'object' THEN to_jsonb((e.value ->> 'provider') || '/' || COALESCE(e.value ->> 'model', ''))
>       ELSE e.value
>     END
>     ORDER BY e.ord
>   )::text
>   FROM jsonb_array_elements(routing_rules.fallbacks::jsonb) WITH ORDINALITY AS e(value, ord)
> )
> WHERE fallbacks IS NOT NULL
>   AND EXISTS (
>     SELECT 1 FROM jsonb_array_elements(routing_rules.fallbacks::jsonb) AS e
>     WHERE jsonb_typeof(e.value) = 'object'
>   );
> ```

> [tab] SQLite
>
> ```sql theme={null}
> UPDATE routing_rules
> SET fallbacks = (
>   SELECT json_group_array(entry)
>   FROM (
>     SELECT CASE e.type
>       WHEN 'object' THEN json_extract(e.value, '$.provider') || '/' || COALESCE(json_extract(e.value, '$.model'), '')
>       ELSE e.value
>     END AS entry
>     FROM json_each(routing_rules.fallbacks) AS e
>     ORDER BY e.key
>   )
> )
> WHERE fallbacks IS NOT NULL
>   AND EXISTS (
>     SELECT 1 FROM json_each(routing_rules.fallbacks) AS e WHERE e.type = 'object'
>   );
> ```

A fallback object without a model becomes "provider/", which keeps the incoming model, the same as the string form. Back up the database before running the update. If you upgrade again later, pin the key on those fallbacks a second time through the API or UI.

## Request/Response Examples

#### Create Capacity-Based Rule

```bash theme={null}
curl -X POST http://localhost:8080/api/routing/rules \
  -H "Content-Type: application/json" \
  -d '{
    "name": "High Budget Fallback",
    "description": "Switch to cheaper provider when budget >85%",
    "enabled": true,
    "cel_expression": "budget_used > 85",
    "targets": [
      { "provider": "groq", "model": "llama-2-70b", "weight": 1 }
    ],
    "fallbacks": ["openai/gpt-3.5-turbo"],
    "scope": "global",
    "priority": 10
  }'
```

#### Create Probabilistic Split Rule

```bash theme={null}
curl -X POST http://localhost:8080/api/routing/rules \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Premium Tier Split",
    "cel_expression": "headers[\"x-tier\"] == \"premium\"",
    "targets": [
      { "provider": "openai", "model": "gpt-4o",   "weight": 0.7 },
      { "provider": "azure",  "model": "gpt-4o",   "weight": 0.3 }
    ],
    "scope": "global",
    "priority": 5
  }'
```

#### Create Rule with Pinned API Key

```bash theme={null}
curl -X POST http://localhost:8080/api/routing/rules \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Pin Production Key for Premium Tier",
    "description": "Always use the dedicated production key for premium requests",
    "enabled": true,
    "cel_expression": "headers[\"x-tier\"] == \"premium\"",
    "targets": [
      {
        "provider": "openai",
        "model": "gpt-4o",
        "key_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
        "weight": 1
      }
    ],
    "scope": "global",
    "priority": 6
  }'
```

#### List Rules by Team Scope

```bash theme={null}
curl http://localhost:8080/api/routing/rules \
  -H "Authorization: Bearer your-token" \
  -G \
  --data-urlencode "scope=team" \
  --data-urlencode "scope_id=team-uuid-123"
```

#### Get In-Memory Rules (Debug)

```bash theme={null}
curl http://localhost:8080/api/routing/rules?from_memory=true \
  -H "Authorization: Bearer your-token"
```

## Additional Resources

> [card] [Provider Routing](by-subject/bifrost/providers/bifrost-providers-provider-routing.md)
>
> Understand how routing rules fit into the complete routing pipeline

> [card] [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
>
> Configure Virtual Keys that scope routing rules

> [card] [Governance](by-subject/bifrost/features/bifrost-features-governance-routing.md)
>
> Learn about the governance layer (applied after routing rules determine provider selection when no rule matches)

> [card] [CEL Language Spec](https://github.com/google/cel-spec)
>
> Complete CEL expression language documentation
