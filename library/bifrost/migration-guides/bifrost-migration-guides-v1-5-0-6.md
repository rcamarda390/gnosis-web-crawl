---
title: "Migrating to v1.5.0: What changed"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: What changed."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-5.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-7.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: What changed.

## What changed

| Field / surface | Status |
| - | - |
| client.allow_direct_keys in config.json | Removed — field is no longer recognized; ignored if present |
| client_config.allow_direct_keys over PUT /api/config | Removed — field is dropped from the request payload |
| Web UI Settings → Security → "Allow Direct API Keys" toggle | Removed |
| Authorization: Bearer sk-... header → upstream provider | No longer forwarded as a direct key. Bearer values starting with sk-bf- continue to work as virtual keys |
| x-api-key / x-goog-api-key header → upstream provider | No longer forwarded as a direct key |
| x-bf-bedrock-api-key / x-bf-bedrock-access-key / x-bf-bedrock-secret-key / x-bf-bedrock-session-token / x-bf-bedrock-region | No longer extracted by the Bedrock integration |
| x-bf-azure-endpoint + bare Authorization header on Azure OpenAI integration routes | No longer extracted as a direct Azure key |
| Database column config_client.allow_direct_keys | Auto-dropped on first startup of v1.5.0 |
| schemas.BifrostContextKeyDirectKey (Go SDK constant) | Removed — code referencing it will fail to compile |
| Bifrost.getAllSupportedKeys / getKeysForBatchAndFileOps / selectKeyFromProviderForModelWithPool DirectKey branches | Removed — these no longer special-case a caller-supplied key |

## How to update

1. Remove the field from config.json:

```diff theme={null}
{
  "client": {
    "enable_logging": true,
-   "allow_direct_keys": false,
    "allowed_origins": ["*"]
  }
}
```

The field is silently ignored, but leaving it in is misleading.

2. Remove the field from any REST API integration that calls PUT /api/config: the field has been dropped from the client_config schema.

3. Migrate any HTTP caller that relied on header-passed keys:

* For per-tenant or per-user key isolation: create a Bifrost virtual key per tenant (with budgets, rate limits, and provider/model allow-lists) and have callers send Authorization: Bearer sk-bf-<tenant-vk>.
* For routing requests across multiple provider keys: add the keys to Bifrost via POST /api/providers/{provider}/keys and let Bifrost handle weighted selection and rotation.
* For Bedrock callers using AWS credentials in x-bf-bedrock-* headers: add a Bedrock provider key with the same credentials (access_key, secret_key, region, optional session_token) via the providers API and reference it from your virtual key.
* For Azure direct-key callers using x-bf-azure-endpoint + Authorization: add the Azure deployment as a provider key with azure_key_config.endpoint and reference it from your virtual key.

4. Migrate Go SDK callers off BifrostContextKeyDirectKey:

The constant is gone. Replace any in-process injection with one of the following supported alternatives.

Before (no longer compiles):

```go theme={null}
ctx = context.WithValue(ctx, schemas.BifrostContextKeyDirectKey, schemas.Key{
    Value:  *schemas.NewEnvVar("sk-runtime-secret"),
    Models: []string{"gpt-4o"},
    Weight: 1.0,
})
```

After — register the key with the account, then pin by ID or name:

## How to update (cont. 1)

```go theme={null}
// In your schemas.Account implementation, return the key from GetKeysForProvider.
// Each registered key has a stable ID and Name; reference either one from the request context.

ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyName, "runtime-secret")
// or
ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyID, "<key-id-from-account>")
```

If your account is database-backed, add the key via POST /api/providers/{provider}/keys. If you maintain a custom in-memory Account, return the key from GetKeysForProvider. Both routes give you the same per-request pinning behaviour DirectKey provided, plus governance, rotation on retry, and per-key cost attribution.

For providers that allow keyless requests (ambient credentials, IAM roles, etc.), BifrostContextKeySkipKeySelection is unchanged.
