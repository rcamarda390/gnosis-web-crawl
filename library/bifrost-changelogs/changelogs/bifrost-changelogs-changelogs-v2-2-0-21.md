---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 23)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 23)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-20.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-22.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 23).

## 🐙 Closed GitHub Issues (cont. 23)

* feat: model pricing supports time-of-day peak and off-peak rates. TableModelPricing gains off_peak_cost_multiplier (a nullable float) and peak_hours (a JSON-serialized PeakHoursSchedule of recurring weekly windows using IANA timezone names, weekday numbers and half-open HH:MM intervals that may wrap past midnight), added by migration add_time_of_day_pricing_columns and aliased into the datasheet package so the JSON shape stays self-contained. The cost engine evaluates the schedule against the request start time and scales usage-based charges by the multiplier when the request falls outside every peak window, applied once in computeCostFromInput so every modality is covered; flat CostPerRequest and SearchQueriesCost fees are excluded, as is AdditionalCost, which is discounted independently through its own pricing rows. Both fields are exposed on PricingPatch in the OpenAPI and governance schemas, with off_peak_cost_multiplier bounded to (0, 1]
* feat: SecretVar.RedactedIfSecret() is used for non-credential fields in ProviderConfig.Redacted(), Config.GetAllKeys() and Config.RedactMCPClientConfig(), so regions, endpoints, service URLs and MCP connection strings surface as plaintext while anything env-var or vault-backed stays masked
* feat: GA realtime transcription sessions are routed, governed, logged and priced through the normal framework pipeline, resolving the routing model from the nested audio.input.transcription.model that arrives in session.update rather than from the connect URL
* feat: a use_openai_endpoints column on the provider keys table, added by migration add_use_openai_endpoints_column, opts a Bedrock key or alias into Bedrock's OpenAI-compatible endpoints instead of Converse
* feat: the reserved tool-namespace list a provider keeps for its own server tools is read from the datasheet row reserved_tool_namespaces, so a namespace collision check no longer requires a code change

## 🐙 Closed GitHub Issues (cont. 24)

* fix: exchangeRefreshToken includes client_secret only when the secret is non-empty, matching exchangeCodeForTokensWithPKCE. Public OAuth2 clients registered against servers that support only token_endpoint_auth_method: none have no secret, and unconditionally setting client_secret= sent an empty client_secret_post attempt that strict authorization servers answered with invalid_client, flipping the token row to needs_reauth even though the refresh token was valid
* fix: the virtual key allowed_models: ["*"] handling for governance is reverted, returning the wildcard-with-empty-synced-catalog case to its previous behaviour

compat

0.3.0

* fix: removed the namespace-tool flattening that ran under should_convert_params; it spliced nested functions into the top-level list without a namespace prefix, so two namespaces sharing a function name produced duplicate tool names and an upstream 400. Flattening now lives in Bifrost core for every provider whose wire lacks the namespace type, with unique <namespace>__<function> names and response-side mapping back. should_convert_params is still accepted so existing configs load, but it no longer changes any request
* chore: upgraded core to v1.9.0 and framework to v1.7.0

governance

1.8.0
