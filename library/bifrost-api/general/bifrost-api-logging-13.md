---
title: "Logging: GET /api/logs/filterdata: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/filterdata: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-12.md
  - by-subject/bifrost-api/general/bifrost-api-logging-14.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/filterdata: parameters.

## GET /api/logs/filterdata: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| dimensions | query | no | string | Comma-separated dimensions to return. One or more of models, aliases, selected_keys, virtual_keys, routing_rules, routing_engines, stop_reasons, tool_call_names, apps, user_agents, teams, customers, users, business_units, projects, topics, metadata_keys. Unrecognised values are ignored, and asking for none returns every dimension. |
| q | query | no | string | Free-text search within the requested dimensions. Passing it bypasses the response cache. |

## GET /api/logs/filterdata: responses

Response 200: Successful response

Content type: application/json. Schema: object
Available filter data response

- models: array of string
- selected_keys: array of Key
  - id: string. Unique identifier for the key
  - name: string. Name of the key
  - value: one of: string, object. API key value (redacted in responses)
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - models: array of string. List of models this key can access (whitelist). ["*"] allows every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name; an empty pattern, regex:*, or a pattern that does not compile is rejected with 400. blacklisted_models wins over this list.
  - blacklisted_models: array of string. List of models this key cannot access (blacklist), which wins over models. ["*"] blocks every model. An entry starting with regex: is an RE2 pattern matched case-insensitively against the whole model name; an empty pattern, regex:*, or a pattern that does not compile is rejected with 400.
  - weight: number. Weight for load balancing. A negative weight is rejected with 400. A key with weight 0 is picked only when no other eligible key has a positive weight; when every weight is 0, keys are picked uniformly.
  - aliases: object, map of string to string. Model alias mappings - maps a user-facing model name to a provider-specific identifier (deployment name, inference profile ID, fine-tuned model ID, etc.)
  - azure_key_config: object. Azure-specific key configuration
