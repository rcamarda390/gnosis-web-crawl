---
title: "Routing: Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing: Troubleshooting."
relates_to: ["bifrost-features-governance-routing", "bifrost-features-governance-routing-4"]
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing: Troubleshooting.

## Troubleshooting

### Model Catalog Sync Failures

If you see warnings like this in your Bifrost logs during startup or provider updates:

```json theme={null}
{"level":"warn","time":"2026-01-13T14:18:53+05:30","message":"failed to list models for provider ollama: failed to execute HTTP request to provider API"}
```

**What this means:**

* Bifrost attempted to call the provider's list models API to populate the Model Catalog
* The request failed (network issue, provider unavailable, incorrect credentials, etc.)
* If your Virtual Key has `allowed_models: []` (empty) for this provider, **all models will be denied**. Use `["*"]` to allow all models.

**How to fix:**

1. Check that the provider is correctly configured and accessible
2. Verify network connectivity to the provider's API
3. Ensure API credentials are valid
4. Use `allowed_models: ["*"]` to allow all models, or specify an explicit list for critical providers

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
