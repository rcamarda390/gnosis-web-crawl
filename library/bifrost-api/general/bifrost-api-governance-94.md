---
title: "Governance: POST /api/teams: responses (cont. 3)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/teams: responses (cont. 3)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-93.md
  - by-subject/bifrost-api/general/bifrost-api-governance-95.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/teams: responses (cont. 3).

## POST /api/teams: responses (cont. 3)

      - agent_grants: array of object. Agents this key may use. With no grants, the key may use no agent.
      - rate_limit_id: string
      - calendar_aligned: boolean, required
      - allow_all_providers: boolean. When true, this virtual key may use every configured provider. provider_configs still apply as optional per-provider overrides (budgets, rate limits, model allow/blacklists, key selection); a provider without a config gets all models, all keys, and no per-provider limits.
      - relay_configs: array of object. Relays this key may call and which of their routes. With none, the key may call no relay.
      - relay_grants: array of object. Deprecated: use relay_configs. The relays this key may call on every route; a relay granted on only some routes is left out.. Deprecated
      - disable_content_logging: boolean or null. The key's own content-logging decision. Absent or null inherits client.disable_content_logging. true keeps request and response content out of the log store and out of OpenTelemetry export for this key's traffic; other observability connectors follow their own disable_content_logging until they adopt the trace mark. false forces content into the log store even when the client setting is true; observability connectors keep following their own disable_content_logging. When content logging ends up disabled for a request, the log row is still written without content; with client.retain_content_in_object_storage on and an object-storage-backed log store, the full payload is then kept there as hidden content that the API and UI never serve. When client.allow_per_request_content_storage_override is on, the x-bf-disable-content-logging request header still takes precedence over this value for the log store.
      - team: Team. Team configuration
      - customer: Customer. Customer configuration
      - budgets: array of Budget. Budget quotas assigned directly to this virtual key
      - rate_limit: RateLimit. Rate limit configuration

## POST /api/teams: responses (cont. 4)

      - assigned_user: object or null. The user this virtual key is assigned to, or null when it is assigned to a team, a customer, or nothing. Read-only and resolved per request. Enterprise only; always null in the open-source build, which has no user directory. Omitted entirely when the assignee lookup could not be completed, so null always means "nobody is assigned" and an absent field means "not known" - clients should refetch the assignee for the key rather than reading its absence as unassigned.
      - config_hash: string, required
      - created_by_user_id: string. User that created this virtual key, when available
      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
    - config_hash: string
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - budgets: array of Budget. Budgets owned by this team
    - (fields of Budget listed above)
  - virtual_keys: array of VirtualKey or null. Virtual keys assigned to this team. This field may be omitted or returned as null in some responses (for example, when a team is embedded inside a virtual-key response) to avoid nested virtual_keys recursion.
    - (fields of VirtualKey listed above)
  - profile: object
  - config: object
  - claims: object
  - config_hash: string or null
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/teams/{team_id}

Get team (deprecated path)

Returns a specific team by ID.

Operation ID: getTeamLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## GET /api/teams/{team_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| team_id | path | yes | string | Team ID |

## GET /api/teams/{team_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object
