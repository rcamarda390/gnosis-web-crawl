---
title: "Custom Pricing: Request type filtering"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Request type filtering."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-2.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-4.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Request type filtering.

## Request type filtering

request_types is required and must contain at least one value. Only request types that have pricing support are accepted. Stream variants are treated identically to their base type - specifying chat_completion covers both streaming and non-streaming chat requests.

| Type | Description |
| - | - |
| chat_completion | Chat requests (streaming included) |
| text_completion | Legacy text completions (streaming included) |
| responses | Responses API requests (streaming included) |
| embedding | Embedding generation |
| rerank | Reranking |
| decisions | Decision requests (/v1/decisions and its native routes) |
| speech | Text-to-speech (streaming included) |
| transcription | Speech-to-text (streaming included) |
| image_generation | Image generation (streaming included) |
| image_variation | Image variation |
| image_edit | Image editing (streaming included) |
| video_generation | Video generation |
| video_remix | Video remixing |

## Creating an override

> [tab] Web UI
>
> 1. Navigate to Models → Pricing Overrides in the sidebar
>
>    Pricing Overrides Table
>
> 2. Click Create Override
>
> 3. Fill in the form:
>    * Name - a human-readable label
>    * Scope - select the scope kind and provide the matching IDs
>    * Pattern - enter the model name or wildcard prefix
>    * Match type - choose Exact or Wildcard
>    * Request types - select one or more request types (required)
>    * Pricing fields - enter the price values you want to override (only non-zero fields are applied)
>
> 4. Click Save
>
>    Pricing Override Form

## Creating an override (cont. 1)

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/pricing-overrides \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "GPT-4o reduced input cost",
>     "scope_kind": "global",
>     "match_type": "exact",
>     "pattern": "gpt-4o",
>     "request_types": ["chat_completion"],
>     "patch": {
>       "input_cost_per_token": 0.0000025,
>       "output_cost_per_token": 0.000010
>     }
>   }'
> ```
>
> Response:
>
> ```json theme={null}
> {
>   "message": "Pricing override created successfully",
>   "pricing_override": {
>     "id": "550e8400-e29b-41d4-a716-446655440000",
>     "name": "GPT-4o reduced input cost",
>     "scope_kind": "global",
>     "match_type": "exact",
>     "pattern": "gpt-4o",
>     "request_types": ["chat_completion"],
>     "pricing_patch": "{\"input_cost_per_token\":0.0000025,\"output_cost_per_token\":0.00001}",
>     "created_at": "2026-03-20T10:00:00Z",
>     "updated_at": "2026-03-20T10:00:00Z"
>   }
> }
> ```
>
> Update (sparse patch):
>
> Omitted fields are merged from the existing record. When scope_kind is supplied, all scope identifiers are reset first and only explicitly supplied identifiers are retained. The patch field is always replaced in full when provided.
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/pricing-overrides/{id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "patch": {
>       "input_cost_per_token": 0.000002
>     }
>   }'
> ```
>
> Delete:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/governance/pricing-overrides/{id}
> ```
>
> List (with optional filters):
>
> ```bash theme={null}
> # All overrides
> curl http://localhost:8080/api/governance/pricing-overrides
>
> # Filter by scope
> curl "http://localhost:8080/api/governance/pricing-overrides?scope_kind=virtual_key&virtual_key_id=vk-abc123"
>
> # Paginated, with search - supplying limit, offset, or search switches the

## Creating an override (cont. 2)

> # response to the paginated shape (adds total_count, limit, offset)
> curl "http://localhost:8080/api/governance/pricing-overrides?search=gpt-4o&limit=20&offset=0"
> ```
>
> Supported query filters: scope_kind, user_id, virtual_key_id, provider_id, provider_key_id, search, limit, offset.
