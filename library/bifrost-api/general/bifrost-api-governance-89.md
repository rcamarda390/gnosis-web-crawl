---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-88.md
  - by-subject/bifrost-api/general/bifrost-api-governance-90.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 8).

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 8)

  - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
    - virtual_key_id: string, required
    - relay_name: string, required
    - routes: array of string. Routes of the relay allowed, as allowed_models works - ["*"] for every route, including calls no route matches, route IDs for only those routes, and omitted or [] for none.
    - created_at: string (date-time)
  - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated
    - virtual_key_id: string, required
    - relay_name: string, required
    - created_at: string (date-time)
  - disable_content_logging: boolean or null. The key's own content-logging decision. Absent or null inherits client.disable_content_logging. true keeps request and response content out of the log store and out of OpenTelemetry export for this key's traffic; other observability connectors follow their own disable_content_logging until they adopt the trace mark. false forces content into the log store even when the client setting is true; observability connectors keep following their own disable_content_logging. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
  - team: Team. Team configuration
    - id: string
    - name: string
    - customer_id: string
    - customer: Customer. Customer configuration
      - id: string
      - name: string
      - budget_id: string
      - budget: Budget. Budget configuration
      - teams: array of Team

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 9)

      - virtual_keys: array of VirtualKey or null. Virtual keys owned by this customer. Omitted or returned as null by the paginated list endpoint (GET /api/governance/customers with limit/offset/search), which reports virtual_key_count instead; use the single-customer endpoint to retrieve the keys themselves.
      - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
      - config_hash: string
      - created_at: string (date-time)
      - updated_at: string (date-time)
    - budgets: array of Budget. Budgets owned by this team
      - (fields of Budget listed above)
    - virtual_keys: array of VirtualKey or null. Virtual keys assigned to this team. This field may be omitted or returned as null in some responses (for example, when a team is embedded inside a virtual-key response) to avoid nested virtual_keys recursion.
      - (recursive: VirtualKey)
    - profile: object
    - config: object
    - claims: object
    - config_hash: string or null
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - customer: Customer. Customer configuration
    - (fields of Customer listed above)
  - budgets: array of Budget. Budget quotas assigned directly to this virtual key
    - (fields of Budget listed above)
  - rate_limit: RateLimit. Rate limit configuration
    - (fields of RateLimit listed above)
  - assigned_user: object or null. The user this virtual key is assigned to, or null when it is assigned to a team, a customer, or nothing. Read-only and resolved per request. Enterprise only; always null in the open-source build, which has no user directory. Omitted entirely when the assignee lookup could not be completed, so null always means "nobody is assigned" and an absent field means "not known" - clients should refetch the assignee for the key rather than reading its absence as unassigned.
    - id: string, required
    - name: string, required
    - email: string, required
