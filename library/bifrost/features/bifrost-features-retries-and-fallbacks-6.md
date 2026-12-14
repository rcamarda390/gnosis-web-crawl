---
title: "Retries & Fallbacks: Key rotation on per-key failures"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Key rotation on per-key failures."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-5.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-7.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Key rotation on per-key failures.

## Key rotation on per-key failures

> [!NOTE]
>
> Key rotation on retries requires v1.5.0-prerelease4 or later. Rotation on auth (401/403) and billing (402) errors (in addition to rate limits) requires the retry-logic-enhancements release. Rotation on model access, retired model and region block errors, and rotation past permanent failures at max_retries: 0, require the failure-class release.

When you configure multiple API keys for a provider, Bifrost automatically rotates to a fresh key when the failure is bound to the key rather than the request:

* Rate limit (429): this key is rate-limited; another may have spare quota.
* Rejected credential (401, 403, or the provider's own code for a bad key): bad / revoked key, or key lacks permission.
* Exhausted quota (402, OpenAI insufficient_quota, Anthropic "credit balance is too low"): billing issue on this key's account.
* Model this key cannot reach (model_not_found, Azure DeploymentNotFound, Bedrock and Google model errors): no access, no such deployment, no inference profile; another key may have it.
* Retired model (model_decommissioned, "deprecated", "end of its life"): tried on the next key in case its mapping differs, then returned as the provider sent it.
* Region block (unsupported_country_region_territory, Gemini "User location is not supported", Bedrock "unsupported countries"): the block may be bound to this key's project or account (a Gemini free-tier project, a Bedrock account with an unsupported billing address), so the next key is tried; when it is the gateway's own address, the walk ends with the provider's error.

## Key rotation on per-key failures (cont. 1)

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        { "name": "openai-key-1", "value": "env.OPENAI_KEY_1", "models": ["*"], "weight": 1.0 },
        { "name": "openai-key-2", "value": "env.OPENAI_KEY_2", "models": ["*"], "weight": 1.0 },
        { "name": "openai-key-3", "value": "env.OPENAI_KEY_3", "models": ["*"], "weight": 1.0 }
      ],
      "network_config": {
        "max_retries": 5
      }
    }
  }
}
```

Rate-limited keys are tracked in a per-request used set. Once all keys in the pool have been tried, Bifrost resets that set and starts a fresh weighted round — a previously rate-limited key may have free quota by then. With 3 keys and max_retries: 5, Bifrost can cycle through all three keys twice before giving up.

Permanent per-key failures (credential, quota, model access, retired model, region block) are different: the failing key is marked permanently dead for the remainder of the request and is never reset, and the attempt is granted back rather than charged against max_retries, so the walk to the next key happens even at max_retries: 0. If any key was refused for the model or for the request's location, that error is returned. If every configured key ends up permanently dead for an account-level reason (credential, quota) within the configured budget, Bifrost returns 502 upstream_credentials_exhausted and skips any remaining retries; if the pool ran out on a granted attempt, or the refused key is the caller's direct key, the last upstream error is returned as is.

The walk has a cost worth knowing: a model no key can reach, including a typo in the model name, or a region block on the gateway's own address, now costs one upstream call per configured key before the error (or the fallback provider) is reached, instead of one.

## Key rotation on per-key failures (cont. 2)

> [!NOTE]
>
> Rate-limit rotation only applies when max_retries > 0 and more than one key is configured for the provider. Rotation past a permanent per-key failure applies whenever more than one key is configured, whatever max_retries is. With a single key, all retries reuse that key, and a permanent per-key failure ends the request with the provider's error (or 502 when the budget outlasts the key, except for a caller's direct key, whose error is always returned as sent).

## Fallbacks

Fallbacks provide automatic failover to a different provider when the primary fails, after whatever retries it was given. Each fallback is tried in order until one succeeds.
