---
title: "Migrating to v1.5.0: How to update"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v1.5.0: How to update."
relates_to: ["bifrost-migration-guides-v1-5-0", "bifrost-migration-guides-v1-5-0-5", "bifrost-migration-guides-v1-5-0-7"]
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v1.5.0: How to update.

## How to update

**If you read `selected_key_id` from plugin context to attribute failed requests:**

**Before:**

```go theme={null}
keyID, _ := ctx.Value(schemas.BifrostContextKeySelectedKeyID).(string)
// keyID was always populated, even on error
```

**After:**

```go theme={null}
// Populated on success (or for single-key / pinned / sticky flows on error):
keyID, _ := ctx.Value(schemas.BifrostContextKeySelectedKeyID).(string)

// For full attribution across all retry attempts (including failures):
if trail, ok := ctx.Value(schemas.BifrostContextKeyAttemptTrail).([]schemas.KeyAttemptRecord); ok {
    for _, record := range trail {
        // record.KeyID, record.KeyName, record.FailReason
    }
}
```

**If you consume `selected_key_id` from the logging REST API:**

The `selected_key_id` field on a `LogEntry` may now be an empty string when the request failed after exhausting all retries. Use `attempt_trail` for the full per-attempt key history.

<Note>
  Single-key, pinned (`x-bf-key-id` / `x-bf-key-name`), and session-sticky requests are unaffected - they never rotate keys, so `selected_key_id` remains populated on failure for those flows.
</Note>

***

## Breaking Change 14: Direct Key Bypass Removed (HTTP Gateway and Go SDK)

The "Direct Key Bypass" feature has been **removed entirely** in v1.5.0, on both surfaces:

* **HTTP gateway:** the `allow_direct_keys` config flag and the header pass-through (`Authorization`, `x-api-key`, `x-goog-api-key`, plus the Bedrock `x-bf-bedrock-*` and Azure `x-bf-azure-endpoint` integration paths) no longer forward keys to upstream providers.
* **Go SDK:** the `schemas.BifrostContextKeyDirectKey` context value has been deleted, along with the documented "Direct Key (Go SDK Only)" API.

**All requests must now resolve to a Bifrost-managed provider key**, either implicitly (the configured key pool plus weighted selection) or by pinning a registered key via `BifrostContextKeyAPIKeyID` / `BifrostContextKeyAPIKeyName` (Go SDK) or virtual keys (`sk-bf-*`, HTTP).

## What changed

| Field / surface | Status |
| - | - |
| `client.allow_direct_keys` in `config.json` | **Removed** — field is no longer recognized; ignored if present |
| `client_config.allow_direct_keys` over `PUT /api/config` | **Removed** — field is dropped from the request payload |
| Web UI **Settings → Security → "Allow Direct API Keys"** toggle | **Removed** |
| `Authorization: Bearer sk-...` header → upstream provider | **No longer forwarded** as a direct key. Bearer values starting with `sk-bf-` continue to work as virtual keys |
| `x-api-key` / `x-goog-api-key` header → upstream provider | **No longer forwarded** as a direct key |
| `x-bf-bedrock-api-key` / `x-bf-bedrock-access-key` / `x-bf-bedrock-secret-key` / `x-bf-bedrock-session-token` / `x-bf-bedrock-region` | **No longer extracted** by the Bedrock integration |
| `x-bf-azure-endpoint` + bare Authorization header on Azure OpenAI integration routes | **No longer extracted** as a direct Azure key |
| Database column `config_client.allow_direct_keys` | **Auto-dropped** on first startup of v1.5.0 |
| `schemas.BifrostContextKeyDirectKey` (Go SDK constant) | **Removed** — code referencing it will fail to compile |
| `Bifrost.getAllSupportedKeys` / `getKeysForBatchAndFileOps` / `selectKeyFromProviderForModelWithPool` DirectKey branches | **Removed** — these no longer special-case a caller-supplied key |
