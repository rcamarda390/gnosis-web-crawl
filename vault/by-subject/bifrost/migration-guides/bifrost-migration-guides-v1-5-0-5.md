---
title: "Migrating to v1.5.0: Breaking Change 11: Go SDK - `ExtraFields` Model Fields Renamed"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Migrating to v1.5.0: Breaking Change 11: Go SDK - `ExtraFields` Model Fields Renamed."
relates_to: ["bifrost-migration-guides-v1-5-0", "bifrost-migration-guides-v1-5-0-4", "bifrost-migration-guides-v1-5-0-6"]
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Migrating to v1.5.0: Breaking Change 11: Go SDK - `ExtraFields` Model Fields Renamed.

## Breaking Change 11: Go SDK - `ExtraFields` Model Fields Renamed

`ModelRequested string` has been replaced by two fields on `BifrostResponseExtraFields` and `BifrostErrorExtraFields`.

**Before:**

```go theme={null}
model := response.ExtraFields.ModelRequested
```

**After:**

```go theme={null}
// The alias the caller passed as "model" in the request
original := response.ExtraFields.OriginalModelRequested

// The actual identifier sent to the provider API
// Equals OriginalModelRequested when no alias is configured
resolved := response.ExtraFields.ResolvedModelUsed
```

The same rename applies to `BifrostErrorExtraFields`.

**JSON tag changes:**

| Old | New |
| - | - |
| `"model_requested"` | `"original_model_requested"` + `"resolved_model_used"` |

***

## Breaking Change 12: Go SDK - `StreamAccumulatorResult` Field Renamed

`Model string` has been replaced by two fields on `StreamAccumulatorResult` (returned by tracer streaming accumulation methods).

**Before:**

```go theme={null}
result.Model
```

**After:**

```go theme={null}
result.RequestedModel // original alias from the caller
result.ResolvedModel  // actual model identifier used by the provider
```

***

## Breaking Change 13: `selected_key_id` Cleared on Terminal Retry Failures

With the introduction of multi-key retry rotation, `selected_key_id` (and `selected_key_name`) in the request context are **cleared when all retry attempts fail**. Previously, these fields always reflected the key that was selected for the request, even on error.

The `attempt_trail` is now the authoritative record of every key tried and why each attempt failed.

## What changed

| Field | Before | After |
| - | - | - |
| `selected_key_id` | Always set, even on error | Empty string when all retries exhausted |
| `selected_key_name` | Always set, even on error | Empty string when all retries exhausted |
| `attempt_trail` | Not present | Array of `{ attempt, key_id, key_name, fail_reason, triggered_rotation }` per attempt. `fail_reason` is set on every failed attempt; `triggered_rotation` is always present, set to `true` only when this attempt's per-key failure (rate-limit (429), auth (401/403), or billing (402)) caused the next retry to switch keys, `false` otherwise. |

## Impact on logging and telemetry plugins

The built-in **logging plugin** writes `selected_key_id` and `selected_key_name` directly to each log record. For multi-key requests that exhaust all retries, both fields will be empty in the stored log entry. The `attempt_trail` column captures the full per-attempt key history and is the correct field to use for failure attribution.

The built-in **telemetry plugin** emits `selected_key_id` and `selected_key_name` as span attributes. For exhausted-retry failures these attributes will be empty strings on the error span. The `attempt_trail` span attribute contains the full rotation history.

If you run a custom plugin or downstream log consumer that filters or groups by `selected_key_id` to track which key caused a failure, you must update it to handle the empty-string case and read from `attempt_trail` when attribution is needed.
