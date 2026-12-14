---
title: "Retries & Fallbacks: Real-world scenarios (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Real-world scenarios (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-9.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Real-world scenarios (cont. 1).

## Real-world scenarios (cont. 1)

Two Azure keys point at different resources; only the second has a gpt-4o deployment. The first returns 404 DeploymentNotFound, which is classified model_access: key 1 is marked dead for this request and key 2 serves it, at max_retries: 0. If neither key had the deployment, the caller would get the 404 back, not a credentials error. A request pinned to key 1 by key id or name, or held on it by session affinity, has no other key to walk to and gets the 404 at once.

## Plugin execution

Routing runs once per request, before the primary attempt: routing rules, virtual key load balancing and the model catalog decide the chain, and fallbacks do not re-run them. Each fallback attempt then runs the per-attempt plugins again:

* Semantic cache checks run again (the fallback provider may have a cached response)
* Governance checks the fallback provider and model against the virtual key, and applies its budgets and rate limits
* Logging captures the fallback attempt separately
* MCP tools are added to the request again

A fallback also drops what belonged to the first attempt: the caller's key pin (x-bf-api-key-id, x-bf-api-key), a routing rule's key pin, and the caller's [direct key](by-subject/bifrost/providers/bifrost-providers-request-options.md), so it runs on the fallback provider's own keys, or the key the fallback entry names. Raw request passthrough is turned off when the fallback provider cannot take the caller's native body, for example a /genai request falling back to a provider other than Google.

Plugin fallback control: Plugins can prevent fallbacks from being triggered for specific error types. For example, a security plugin might disable fallbacks for compliance reasons. When a plugin sets AllowFallbacks = false on the error, the fallback chain is skipped entirely and the original error is returned immediately.

## Next steps

* [Keys Management](by-subject/bifrost/features/bifrost-features-keys-management.md) - Configure multiple API keys per provider to enable key rotation on retries
* [Governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Use virtual keys and routing rules to control which providers are used
* [Observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Track retry counts and fallback usage in your logs
