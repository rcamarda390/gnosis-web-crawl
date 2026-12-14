---
title: "Aliasing Models: Tracking in responses"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/aliasing-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Aliasing Models: Tracking in responses."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models.md
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models-3.md
  - by-subject/bifrost/providers/bifrost-providers-aliasing-models-5.md
---

# Aliasing Models

> Source: https://docs.getbifrost.ai/providers/aliasing-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Aliasing Models: Tracking in responses.

## Tracking in responses

Every response includes a routing_info block in extra_fields describing the routing decisions Bifrost made:

```json theme={null}
{
  "extra_fields": {
    "routing_info": {
      "provider": "openai",
      "model": "best-model",
      "key": "production-key",
      "resolved_key_alias": {
        "model_id": "gpt-4o-2024-11-20",
        "model_name": "gpt-4o"
      },
      "requested_provider": "openai",
      "requested_model": "best-model"
    }
  }
}
```

| Field | Description |
| - | - |
| routing_info.provider | Provider that handled the request |
| routing_info.model | Model name this attempt was routed to, after any routing rule rewrite (the LHS of the alias map when an alias matched) |
| routing_info.key | Human-friendly name of the key used |
| routing_info.resolved_key_alias | Present only when an alias matched. Carries the wire model_id, the canonical model_name (if set), and the resolved model_family (if set). |
| routing_info.is_fallback | true when the request was served by a fallback attempt rather than the primary |
| routing_info.primary_provider / routing_info.primary_model | Populated on fallback attempts with the primary attempt's provider/model |
| routing_info.requested_provider / routing_info.requested_model | What the caller sent, before routing rules, load balancing or session routing rewrote it. requested_provider is omitted when the caller sent a bare model. |

Each field is also sent as a response header, so SDK routes whose body has no extra_fields can read it: x-bifrost-routing-info-provider, x-bifrost-routing-info-model, x-bifrost-routing-info-requested-model, and so on; see [Response Headers](by-subject/bifrost/providers/bifrost-providers-response-headers.md).

When no alias matches, resolved_key_alias is omitted and model carries the wire identifier directly.

## Tracking in responses (cont. 1)

> [!NOTE]
>
> extra_fields.provider, extra_fields.original_model_requested, and extra_fields.resolved_model_used are deprecated but still populated for backward compatibility. New consumers should read from routing_info. Despite its name, original_model_requested is the model after routing rules ran; the model the caller sent is routing_info.requested_model.

## Dynamic Aliasing

Dynamic aliasing uses [Routing Rules](by-subject/bifrost/providers/bifrost-providers-routing-rules.md) to rewrite the model at request time based on a CEL expression. Unlike static aliases (which are fixed to a key), dynamic aliases fire conditionally and are scoped - so the same model name can resolve differently depending on who is making the request.

## How scopes make it dynamic

Routing rules are organized into four scopes, evaluated in priority order:

```
Virtual Key scope  →  Team scope  →  Customer scope  →  Global scope
```

This means you can configure aliasing at any level of your org hierarchy. For example:

* Global scope aliases "best-model" → "gpt-4o-mini" (cost-effective default for everyone)
* Team scope for the AI team overrides "best-model" → "claude-3-5-sonnet-20241022" (more capable)
* Virtual Key scope for a specific VK overrides "best-model" → "o1" (highest capability, specific use case)

Each requester gets the right model behind the same name, with zero changes to the application.

## Example: alias based on request type

```json theme={null}
{
  "name": "route-embeddings-to-fast-model",
  "cel_expression": "request_type == 'embedding' && model == 'embedder'",
  "targets": [
    { "model": "text-embedding-3-small", "weight": 1.0 }
  ],
  "scope": "global"
}
```

Any request with model: "embedder" that is an embedding request gets routed to "text-embedding-3-small".

## Example: alias with provider switch

```json theme={null}
{
  "name": "premium-tier-routing",
  "cel_expression": "headers['x-tier'] == 'premium'",
  "targets": [
    { "provider": "anthropic", "model": "claude-3-5-sonnet-20241022", "weight": 1.0 }
  ],
  "scope": "global"
}
```

Premium-tier requests get routed to Anthropic's Sonnet regardless of what model the client sent.
