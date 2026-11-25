---
title: "Built-in Observability: Retry & Key Selection <sup>v1.5.0-prerelease4+</sup> (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: Retry & Key Selection <sup>v1.5.0-prerelease4+</sup> (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-3.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: Retry & Key Selection <sup>v1.5.0-prerelease4+</sup> (cont. 1).

## Retry & Key Selection <sup>v1.5.0-prerelease4+</sup> (cont. 1)

fail_reason is the class's label for the classes that name what the provider refused: rate_limit_error, authentication_error, billing_error, model_access_error, model_retired_error, region_blocked_error. A timeout is request_timed_out, or ttft_timeout when a stream's first-token limit cut it. A cancelled attempt has none. For other failures it is the provider's own error type, falling back to unknown.

Example attempt_trail — two rate-limit rotations then success on a third key:

```json theme={null}
"attempt_trail": [
  { "attempt": 0, "key_id": "key-a", "key_name": "Key A", "fail_reason": "rate_limit_error", "failure_class": "rate_limit", "status_code": 429, "triggered_rotation": true },
  { "attempt": 1, "key_id": "key-b", "key_name": "Key B", "fail_reason": "rate_limit_error", "failure_class": "rate_limit", "status_code": 429, "triggered_rotation": true },
  { "attempt": 2, "key_id": "key-c", "key_name": "Key C", "triggered_rotation": false }
]
```

Permanent per-key failures also rotate to a different key, since the failure is bound to the key, and they do so even at max_retries: 0. A rejected credential:

```json theme={null}
"attempt_trail": [
  { "attempt": 0, "key_id": "key-a", "key_name": "Key A", "fail_reason": "authentication_error", "failure_class": "credential", "status_code": 401, "triggered_rotation": true },
  { "attempt": 1, "key_id": "key-b", "key_name": "Key B", "triggered_rotation": false }
]
```

A model the first key cannot reach (an Azure deployment that exists only on the second key's resource):

```json theme={null}
"attempt_trail": [
  { "attempt": 0, "key_id": "key-a", "key_name": "Key A", "fail_reason": "model_access_error", "failure_class": "model_access", "status_code": 404, "triggered_rotation": true },
  { "attempt": 1, "key_id": "key-b", "key_name": "Key B", "triggered_rotation": false }
]
```

## Retry & Key Selection <sup>v1.5.0-prerelease4+</sup> (cont. 2)

Network/5xx retries reuse the same key: they are transient server issues, not per-key problems. triggered_rotation is therefore false on network-error attempts even when a retry follows (a network error carries Bifrost's own provider_connection_failed type and a synthetic 502):

```json theme={null}
"attempt_trail": [
  { "attempt": 0, "key_id": "key-a", "key_name": "Key A", "fail_reason": "provider_connection_failed", "failure_class": "transient", "status_code": 502, "triggered_rotation": false },
  { "attempt": 1, "key_id": "key-a", "key_name": "Key A", "fail_reason": "rate_limit_error", "failure_class": "rate_limit", "status_code": 429, "triggered_rotation": true },
  { "attempt": 2, "key_id": "key-b", "key_name": "Key B", "triggered_rotation": false }
]
```

For terminal failures (no retry happens, including non-retryable errors), the trail has a single entry with fail_reason set and triggered_rotation false:

```json theme={null}
"attempt_trail": [
  { "attempt": 0, "key_id": "key-a", "key_name": "Key A", "fail_reason": "invalid_request_error", "failure_class": "caller_fault", "status_code": 400, "triggered_rotation": false }
]
```

attempt_trail is null / absent when the request succeeded on the first try without retries.

## Custom Metadata

* Logging Headers: Capture configured request headers (e.g., X-Tenant-ID) into log metadata
* Ad-hoc Headers: Any x-bf-lh-* prefixed header is automatically captured into metadata
* See Logging Headers below for full details

## Multimodal & Tool Support

* Audio Processing: Speech synthesis and transcription inputs/outputs
* Vision Analysis: Image URLs and vision model responses
* Tool Execution: Function calling arguments and results

Multimodal Request Tracing
