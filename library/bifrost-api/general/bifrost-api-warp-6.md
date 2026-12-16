---
title: "Warp: PUT /api/warp/config: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: PUT /api/warp/config: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-5.md
  - by-subject/bifrost-api/general/bifrost-api-warp-7.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: PUT /api/warp/config: responses.

## PUT /api/warp/config: responses

Response 200: The updated configuration

Content type: application/json. Schema: WarpConfig
Warp's deployment-wide settings, as returned by the read API. The stored provider credential is never included. api_key_id names which of the provider's configured keys Warp uses - a reference, not a secret, so the settings form can render "configured" without the key itself ever leaving the server: a dashboard session is a weaker credential than the provider key it would otherwise reveal.

## PUT /api/warp/config: responses (cont. 1)

- configured: boolean, required. Whether Warp has everything it needs to answer a question: enabled, with a provider and a model, and an embedding space - embedding provider, embedding model, a positive embedding dimension and a namespace - since semantic search over the logs is part of answering. A key is deliberately not part of this test, since a provider using ambient credentials legitimately needs none.
- enabled: boolean, required. Whether the operator has switched Warp on.
- provider: string, required. The provider of Warp's default model, e.g. openai. The default answers every chat request that names no model.
- model: string, required. Warp's default model.
- api_key_id: string. Which of the provider's configured keys the default model uses. A reference, not a credential, so it round-trips in the clear - there is nothing here worth redacting. Empty when the provider needs no key.
- virtual_key_id: string. ID of the virtual key Warp's model calls present when the person asking has no user identity of their own: the local admin, or a deployment without an identity provider. A reference, not the key. Absent when none is set.
- additional_models: array of WarpModel. The other models an operator has exposed. A chat request may name any of them, or the default, by provider and model; nothing else is accepted. Omitted when only the default is configured.
  - (fields of WarpModel listed above)
- max_iterations: integer, required. How many times Warp may call tools and feed the results back before it must answer with what it has. Resolved value, so a row that never set one reports the default rather than zero.. Default: 8
- request_timeout_seconds: integer, required. Bound on a single upstream call. Resolved value.. Default: 120
