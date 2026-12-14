---
title: "Load Balance: Direct Keys"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/keys-management.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Load Balance: Direct Keys."
relates_to:
  - by-subject/bifrost/features/bifrost-features-keys-management.md
  - by-subject/bifrost/features/bifrost-features-keys-management-2.md
---

# Load Balance

> Source: https://docs.getbifrost.ai/features/keys-management.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Load Balance: Direct Keys.

## Direct Keys

A caller can send its own provider key instead of using the keys stored in Bifrost. Two things must both be set:

* Allow Direct API Keys turned on under Config > Security in the UI, or client.allow_direct_keys: true in config.json. It is off by default.
* The request header x-bf-direct-key: true. The key is then read from Authorization: Bearer, x-api-key or x-goog-api-key. A virtual key in those headers is never treated as a direct key.

From the Go SDK, set schemas.BifrostContextKeyDirectKey on the context; no flag is needed.

A direct key is used as given: it skips key selection, model filtering and any key pin, and is used on the first provider of the chain, its retries included, and on nothing after it. Every fallback, including one on the same provider, runs on the keys stored in Bifrost. When the provider refuses the caller's key, Bifrost returns the provider's own error. See [Direct API key](by-subject/bifrost/providers/bifrost-providers-request-options.md) for the details.

> [!NOTE]
>
> The Bedrock x-bf-bedrock-* and Azure x-bf-azure-endpoint header paths removed in v1.5 have not come back. Direct keys were reintroduced in v1.5.6 with the x-bf-direct-key header.
