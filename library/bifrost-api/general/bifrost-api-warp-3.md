---
title: "Warp: GET /api/warp/config"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Warp: GET /api/warp/config."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-warp.md
  - by-subject/bifrost-api/general/bifrost-api-warp-2.md
  - by-subject/bifrost-api/general/bifrost-api-warp-4.md
---

# Warp

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#warp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Warp: GET /api/warp/config.

## GET /api/warp/config

Read Warp configuration

Returns Warp's settings for the settings page. The stored provider
credential is never included. The response carries api_key_id, a
reference to one of the provider's configured keys, not the key itself.

A deployment that has never configured Warp gets 200 with
configured: false and the default values, not a 404. The settings page
needs to render its empty form, and a 404 would make "never set up"
indistinguishable from "this build has no Warp route".

Enterprise RBAC: requires Warp View. The chat panel reads this route
too, so Warp chat users need it as well as WarpSession View.

Operation ID: getWarpConfig. Auth: ManagementBearerAuth.

## GET /api/warp/config: responses

Response 200: Warp configuration

Content type: application/json. Schema: WarpConfig
Warp's deployment-wide settings, as returned by the read API. The stored provider credential is never included. api_key_id names which of the provider's configured keys Warp uses - a reference, not a secret, so the settings form can render "configured" without the key itself ever leaving the server: a dashboard session is a weaker credential than the provider key it would otherwise reveal.

## GET /api/warp/config: responses (cont. 1)

- configured: boolean, required. Whether Warp has everything it needs to answer a question: enabled, with a provider and a model, and an embedding space - embedding provider, embedding model, a positive embedding dimension and a namespace - since semantic search over the logs is part of answering. A key is deliberately not part of this test, since a provider using ambient credentials legitimately needs none.
- enabled: boolean, required. Whether the operator has switched Warp on.
- provider: string, required. The provider of Warp's default model, e.g. openai. The default answers every chat request that names no model.
- model: string, required. Warp's default model.
- api_key_id: string. Which of the provider's configured keys the default model uses. A reference, not a credential, so it round-trips in the clear - there is nothing here worth redacting. Empty when the provider needs no key.
- virtual_key_id: string. ID of the virtual key Warp's model calls present when the person asking has no user identity of their own: the local admin, or a deployment without an identity provider. A reference, not the key. Absent when none is set.
- additional_models: array of WarpModel. The other models an operator has exposed. A chat request may name any of them, or the default, by provider and model; nothing else is accepted. Omitted when only the default is configured.
  - provider: string, required. A provider registered in this Bifrost deployment.
  - model: string, required
  - api_key_id: string. Which of the provider's configured keys this model uses. A reference, not a credential. Omitted when the provider's whole key pool is used.
- max_iterations: integer, required. How many times Warp may call tools and feed the results back before it must answer with what it has. Resolved value, so a row that never set one reports the default rather than zero.. Default: 8
- request_timeout_seconds: integer, required. Bound on a single upstream call. Resolved value.. Default: 120
