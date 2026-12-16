---
title: "Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 15)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 15)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-102.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers/{provider}/refresh-models: responses (cont. 15).

## POST /api/providers/{provider}/refresh-models: responses (cont. 15)

  - service_tier: string, nullable. Service tier sent on chat completions and responses requests served by this key, in place of any service_tier the request sets; the request's own tier applies only when neither the key nor the alias sets one. An alias's service_tier overrides the key's. Allowed values by provider: openai auto, default, flex, priority, fast, ultrafast; azure auto, default, flex, priority; anthropic auto, default; vertex and gemini default, flex, priority. Other providers reject it. A value the key's provider does not allow is rejected with 400. Send null on an update to clear it.. One of: auto, default, flex, priority, fast, ultrafast
  - config_hash: string. Hash of config.json version, used for change detection
  - status: string. Status of key (e.g., success, list_models_failed)
  - description: string. Error or status description for the key
- total: integer

Response 400: Bad request. Schema: BifrostError

Response 404: Provider not found. Schema: BifrostError

Response 409: A model refresh is already in progress for this provider. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
