---
title: "Custom Pricing: Creating an override (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing: Creating an override (cont. 1)."
relates_to: ["bifrost-providers-custom-pricing", "bifrost-providers-custom-pricing-3", "bifrost-providers-custom-pricing-5"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing: Creating an override (cont. 1).

## Creating an override (cont. 1)

    ```json theme={null}
    {
      "message": "Pricing override created successfully",
      "pricing_override": {
        "id": "550e8400-e29b-41d4-a716-446655440000",
        "name": "GPT-4o reduced input cost",
        "scope_kind": "global",
        "match_type": "exact",
        "pattern": "gpt-4o",
        "request_types": ["chat_completion"],
        "pricing_patch": "{\"input_cost_per_token\":0.0000025,\"output_cost_per_token\":0.00001}",
        "created_at": "2026-03-20T10:00:00Z",
        "updated_at": "2026-03-20T10:00:00Z"
      }
    }
    ```

    **Update (sparse patch):**

    Omitted fields are merged from the existing record. When `scope_kind` is supplied, all scope identifiers are reset first and only explicitly supplied identifiers are retained. The `patch` field is always replaced in full when provided.

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/pricing-overrides/{id} \
      -H "Content-Type: application/json" \
      -d '{
        "patch": {
          "input_cost_per_token": 0.000002
        }
      }'
    ```

    **Delete:**

    ```bash theme={null}
    curl -X DELETE http://localhost:8080/api/governance/pricing-overrides/{id}
    ```

    **List (with optional filters):**

    ```bash theme={null}
    # All overrides
    curl http://localhost:8080/api/governance/pricing-overrides

    # Filter by scope
    curl "http://localhost:8080/api/governance/pricing-overrides?scope_kind=virtual_key&virtual_key_id=vk-abc123"

    # Paginated, with search - supplying limit, offset, or search switches the
    # response to the paginated shape (adds total_count, limit, offset)
    curl "http://localhost:8080/api/governance/pricing-overrides?search=gpt-4o&limit=20&offset=0"
    ```

    Supported query filters: `scope_kind`, `user_id`, `virtual_key_id`, `provider_id`, `provider_key_id`, `search`, `limit`, `offset`.
  </Tab>

## Creating an override (cont. 2)

  <Tab title="config.json">
    Pricing overrides are defined under `governance.pricing_overrides`. Each entry requires `id`, `name`, `scope_kind`, `match_type`, `pattern`, and `request_types`. The `pricing_patch` is a JSON-encoded string containing only the fields you want to override.

    ```json theme={null}
    {
      "governance": {
        "pricing_overrides": [
          {
            "id": "550e8400-e29b-41d4-a716-446655440000",
            "name": "Global GPT-4o rate",
            "scope_kind": "global",
            "match_type": "exact",
            "pattern": "gpt-4o",
            "request_types": ["chat_completion"],
            "pricing_patch": "{\"input_cost_per_token\":0.0000025,\"output_cost_per_token\":0.00001}"
          },
          {
            "id": "660e8400-e29b-41d4-a716-446655440001",
            "name": "All Claude models for prod VK",
            "scope_kind": "virtual_key",
            "virtual_key_id": "vk-abc123",
            "match_type": "wildcard",
            "pattern": "claude-3*",
            "request_types": ["chat_completion"],
            "pricing_patch": "{\"input_cost_per_token\":0.000003,\"output_cost_per_token\":0.000015}"
          }
        ]
      }
    }
    ```
