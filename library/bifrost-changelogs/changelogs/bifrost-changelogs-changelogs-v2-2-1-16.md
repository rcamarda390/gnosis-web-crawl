---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 25)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 25)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-15.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-17.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 25).

## 🐙 Closed GitHub Issues (cont. 25)

* fix: exchangeRefreshToken includes client_secret only when the secret is non-empty, matching exchangeCodeForTokensWithPKCE. Public OAuth2 clients registered against servers that support only token_endpoint_auth_method: none have no secret, and unconditionally setting client_secret= sent an empty client_secret_post attempt that strict authorization servers answered with invalid_client, flipping the token row to needs_reauth even though the refresh token was valid
* fix: the virtual key allowed_models: ["*"] handling for governance is reverted, returning the wildcard-with-empty-synced-catalog case to its previous behaviour

compat

0.3.1

* chore: upgraded core to v1.9.1 and framework to v1.7.1
* fix: removed the namespace-tool flattening that ran under should_convert_params; it spliced nested functions into the top-level list without a namespace prefix, so two namespaces sharing a function name produced duplicate tool names and an upstream 400. Flattening now lives in Bifrost core for every provider whose wire lacks the namespace type, with unique <namespace>__<function> names and response-side mapping back. should_convert_params is still accepted so existing configs load, but it no longer changes any request

governance

1.8.1

## 🐙 Closed GitHub Issues (cont. 26)

* fix: the billing-idempotency key mixes in the internally minted BillingNonce, so caller-forged x-request-id duplicates can no longer suppress charges
* fix: virtual key credentials are validated before realtime session admission
* chore: upgraded core to v1.9.1 and framework to v1.7.1
* feat: MCP tool logs record governance entity names beside their IDs, so the plugin stamps user_name, team_name, customer_name, business_unit_name and the multi-valued team, customer and business-unit sets onto the log entry at ingestion instead of leaving the dashboard to render raw UUIDs
* feat: endpoint-attributed MCP inspections carry bounded identity (device, app key, server label, tool name, decision) from the gateway into the MCP authorization path, so an inspected tool call is attributed without trusting payload-supplied headers
* feat: governance errors are classified into the normalized error_type vocabulary, so a 429 raised by a governance rate limit is distinguishable from an upstream 429 on bifrost_error_requests_total
* feat: model allow and block lists accept regex: entries. The *_patterns fields added earlier in this release window were withdrawn in favour of the prefix form, which needs no new schema fields
* fix: UsageTracker.Cleanup() cancels and waits for the periodic reset worker before taking its final budget and rate-limit snapshots. It previously dumped first, so trackerCancel() could cancel an in-flight rate-limit dump and fail with failed to dump rate limits to database: context canceled, and the final dump was not guaranteed to be the tracker's last database writer. A queued ticker event can no longer start another reset cycle during shutdown, the current cycle stops when the tracker context is cancelled, and context.Canceled is treated as an expected result only when that context was actually cancelled [@Constantine3](https://github.com/Constantine3)

jsonparser

1.6.4

* chore: upgraded core to v1.9.1 and framework to v1.7.1

logging

1.8.1
