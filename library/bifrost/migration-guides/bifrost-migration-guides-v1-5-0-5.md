---
title: "Migrating to v1.5.0: Breaking Change 13: selected_key_id Cleared on Terminal Retry Failures"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Breaking Change 13: selected_key_id Cleared on Terminal Retry Failures."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-4.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-6.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Breaking Change 13: selected_key_id Cleared on Terminal Retry Failures.

## Breaking Change 13: selected_key_id Cleared on Terminal Retry Failures

With the introduction of multi-key retry rotation, selected_key_id (and selected_key_name) in the request context are cleared when all retry attempts fail. Previously, these fields always reflected the key that was selected for the request, even on error.

The attempt_trail is now the authoritative record of every key tried and why each attempt failed.

## What changed

| Field | Before | After |
| - | - | - |
| selected_key_id | Always set, even on error | Empty string when all retries exhausted |
| selected_key_name | Always set, even on error | Empty string when all retries exhausted |
| attempt_trail | Not present | Array of { attempt, key_id, key_name, fail_reason, triggered_rotation } per attempt. fail_reason is set on every failed attempt; triggered_rotation is always present, set to true only when this attempt's per-key failure (rate-limit (429), auth (401/403), or billing (402)) caused the next retry to switch keys, false otherwise. |

## Impact on logging and telemetry plugins

The built-in logging plugin writes selected_key_id and selected_key_name directly to each log record. For multi-key requests that exhaust all retries, both fields will be empty in the stored log entry. The attempt_trail column captures the full per-attempt key history and is the correct field to use for failure attribution.

The built-in telemetry plugin emits selected_key_id and selected_key_name as span attributes. For exhausted-retry failures these attributes will be empty strings on the error span. The attempt_trail span attribute contains the full rotation history.

If you run a custom plugin or downstream log consumer that filters or groups by selected_key_id to track which key caused a failure, you must update it to handle the empty-string case and read from attempt_trail when attribution is needed.

## How to update

If you read selected_key_id from plugin context to attribute failed requests:

Before:

```go theme={null}
keyID, _ := ctx.Value(schemas.BifrostContextKeySelectedKeyID).(string)
// keyID was always populated, even on error
```

After:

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

If you consume selected_key_id from the logging REST API:

The selected_key_id field on a LogEntry may now be an empty string when the request failed after exhausting all retries. Use attempt_trail for the full per-attempt key history.

> [!NOTE]
>
> Single-key, pinned (x-bf-key-id / x-bf-key-name), and session-sticky requests are unaffected - they never rotate keys, so selected_key_id remains populated on failure for those flows.

## Breaking Change 14: Direct Key Bypass Removed (HTTP Gateway and Go SDK)

The "Direct Key Bypass" feature has been removed entirely in v1.5.0, on both surfaces:

* HTTP gateway: the allow_direct_keys config flag and the header pass-through (Authorization, x-api-key, x-goog-api-key, plus the Bedrock x-bf-bedrock-* and Azure x-bf-azure-endpoint integration paths) no longer forward keys to upstream providers.
* Go SDK: the schemas.BifrostContextKeyDirectKey context value has been deleted, along with the documented "Direct Key (Go SDK Only)" API.

All requests must now resolve to a Bifrost-managed provider key, either implicitly (the configured key pool plus weighted selection) or by pinning a registered key via BifrostContextKeyAPIKeyID / BifrostContextKeyAPIKeyName (Go SDK) or virtual keys (sk-bf-*, HTTP).
