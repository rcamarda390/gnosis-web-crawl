---
title: "v2.3.0: ⚙️ Upgrade Notes (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ⚙️ Upgrade Notes (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-14.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-16.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ⚙️ Upgrade Notes (cont. 4).

## ⚙️ Upgrade Notes (cont. 4)

* Outbound Fetch Redirect Hardening - test-fire private webhooks with an authenticated caller; point datasheet URLs at their final location or use file://.
* Provider base\_url Shape Checked - remove userinfo, query strings and fragments from base_url.
* Direct Keys Stay on Their Provider - pass ?provider= or x-bf-model-provider on direct-key model listings.
* config.json Governance Limits Reconciled Correctly - read virtual key and provider config limits from the key's model configs after the migration.
* Partial Provider Key Updates - send a field explicitly to clear it.
* Weights Must Be Valid Numbers - use weights of 0 or more for keys and greater than 0 for routing targets.
* Duplicate Routing Rule Priority Returns 409 - treat 409 as a request error instead of retrying on 500.
* Dashboard Rankings Under DAC - treat the ranking row id: "other" like unassigned.
* MCP OAuth and Client Fixes - expect 404, not 500, for an unknown MCP client.
* Implicit Prompt Caching for gpt-5.6+ Now Takes Effect - set prompt_cache_options.mode: "explicit" on the request to opt into explicit mode.
* Stream Errors Get a Real HTTP Status - update retry logic and alerts that assumed every stream error was 400.
* Bedrock Incomplete Converse Streams - truncated Converse streams now end with 502.
* Replicate File List Cursor - pass the after cursor exactly as returned; others get 400 invalid pagination cursor.
* Anthropic Error and Stop Fidelity - branch on documented Anthropic error types instead of api_error.
* Error Metrics Report the Real Status - repoint alerts on status_code="unknown" and add error_type to OTel queries.
* OTLP HTTP Metrics to https Endpoints - set tls_ca_cert or keep insecure: true for self-signed collectors.
* Connector Export Gaps - group OTel datapoints by bifrost_instance_id instead of service_instance_id, and review telemetry custom_labels for cardinality.

## ⚙️ Upgrade Notes (cont. 5)

* Postgres Scale Fixes - plan IO for the background index build; set statement_timeout and idle_in_transaction_session_timeout to "0" to keep server defaults.
* ClickHouse Large Team Scopes - set logs_store.config.max_query_size if a ClickHouse settings profile constrains it.
* Semantic Cache Vector Store Consistency - on Weaviate, set threshold to 2 * old - 1 to keep the old hit rate.

## 🐞 Fixed

* Outbound Fetch Redirect Hardening - Pricing and model-parameter datasheets, the MCP library catalog, OAuth2 discovery, registration and token calls, webhook delivery and the config API URL check now enforce the private-network dial policy on every connection and redirect hop, not only the first URL. Failed URL checks on PUT /api/config no longer echo transport details
* Encrypted Session and Virtual Key Lookups - The legacy plaintext fallback for sessions and virtual keys now matches only rows stored in plaintext, so an encrypted row's ciphertext can no longer be used as a session token or virtual key value
* Virtual Key Header Redacted in Traces - x-bf-vk is now treated as a credential and redacted in captured request headers, so observability connectors no longer export it
* Provider base\_url Shape Checked - Provider base_url on create and update must be an origin with an optional path; URLs with credentials, a query (including a bare ?) or a fragment are rejected before anything is stored or dialed
* Direct Keys Stay on Their Provider - A caller's x-bf-direct-key is no longer sent to every configured provider on an unscoped model listing, and drop-in routes (/openai/v1/models, /anthropic/v1/models, /genai/v1beta/models) list only their own provider. A refused direct key returns the provider's own error (for example OpenAI's 401) instead of 502 upstream_credentials_exhausted, and no session key binding is created when the direct key serves
