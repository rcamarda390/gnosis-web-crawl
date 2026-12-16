---
title: "v2.3.0: 🐞 Fixed (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-15.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-17.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 1).

## 🐞 Fixed (cont. 1)

* Every Provider Egress Path Uses proxy\_config - Side fetches (image and document URLs), credential exchanges (Vertex OAuth, Azure Entra ID, Databricks OAuth) and Bedrock runtime calls now go through the provider's proxy_config instead of connecting directly. https:// proxies are reached over TLS (system roots, ca_cert_pem, or skip_tls_verify), proxies are dialed dual-stack so IPv6 proxies work, proxy handshakes are bounded at 30s, runtime proxy changes reach already-created clients, and DisablePathNormalizing is honoured through the proxy-aware client
* No Shutdown Panic From Request-Scoped Work - Work started while serving a request no longer derives its context from the fasthttp request, which could panic with "missing cancel error" during shutdown
* config.json Governance Limits Reconciled Correctly - Budgets and rate limits declared on a virtual key or provider config in config.json are now stored on the key's all-models model config tiers, as the rest of governance expects, and edits to inline budgets (new max_limit, added, removed or moved budgets) apply on reload instead of only at create. Under source_of_truth: config.json, inline budgets and rate limits on teams, customers, keys and provider configs survive the prune (a linked inline rate limit no longer stops startup with a foreign key error), calendar-aligned virtual key budgets keep their alignment after a restart, and a governed team is no longer saved with its own inline budgets
* Model Limits Match Every Spelling of a Model - Model config limits now resolve dated aliases, provider-prefixed, re-cased and padded model names to the same key on both write and lookup, so one provider-less limit covers every alias of a model
* Virtual Key Update Keeps Key Associations - PUT /api/governance/virtual-keys/{id} without key_ids no longer sets allow_all_keys to false and detaches every key; an omitted key_ids now means unchanged (thanks [@xiechimon](https://github.com/xiechimon)!)

## 🐞 Fixed (cont. 2)

* Partial Provider Key Updates - PUT /api/providers/{provider}/keys/{key_id} now keeps fields left out of the body (value, weight, provider configs) instead of resetting them; fields sent explicitly, even as empty values, are still applied
* Fallback Usage Billed After a Billed Primary - Billing dedup no longer drops a fallback's usage when the primary attempt was already billed
* Team Calendar Alignment Kept After Restart - Calendar-aligned team budgets keep their alignment after a restart
* Weights Must Be Valid Numbers - Negative or non-finite weights on provider keys and virtual key provider configs, and routing targets with a weight of 0 or less, are now rejected. Key selection uses float math, so a bad stored weight can no longer panic a provider worker and tiny weights are no longer truncated
* Duplicate Routing Rule Priority Returns 409 - Creating or updating a routing rule with a priority already used in the same scope now returns 409 Conflict with the priority and the real scope ID, instead of 500 with a pointer address
* Session Affinity and Session-Bound Key Fallback - When a session is bound to a key the provider rejects outright (credential, quota or model access), the request moves to another eligible key and the session rebinds to it, instead of failing with 502 upstream_credentials_exhausted; keys pinned with x-bf-api-key/x-bf-api-key-id still fail immediately. A session no longer binds to a fallback that served a request sent with the caller's direct key, no longer moves a request pinned with x-bf-api-key-id / x-bf-api-key off the head provider, and drops its binding to a key removed from a single-key pool
