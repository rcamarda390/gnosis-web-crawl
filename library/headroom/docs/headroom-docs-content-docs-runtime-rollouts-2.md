---
title: "Runtime Rollouts: Machine-readable status and provenance"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/runtime-rollouts.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Runtime Rollouts: Machine-readable status and provenance."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-runtime-rollouts.md
---

# Runtime Rollouts

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/runtime-rollouts.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Runtime Rollouts: Machine-readable status and provenance.

## Machine-readable status and provenance

Inspect a supplied configuration without starting the proxy:

```bash
headroom rollout status --json
```

Inspect the actual running process through the supported black-box endpoint:

```bash
curl http://127.0.0.1:8787/stats
```

The Python proxy publishes the object at /stats.rollout. The Rust front proxy,
when deployed, publishes its own effective snapshot at /rollout/status; this
keeps each process's distinct feature registry and decisions independently
observable.

The /stats.rollout object and CLI output contain no secrets. They include:

```json
{
  "schema_version": 1,
  "policy_version": "1",
  "channel": "stable",
  "unsafe_override": false,
  "registry_digest": "sha256:...",
  "snapshot_digest": "sha256:...",
  "qualification_eligible": true,
  "features": [
    {
      "name": "tool_result_interceptors",
      "available_in": "canary",
      "default_enabled_in": null,
      "requested": false,
      "disabled": false,
      "enabled": false,
      "decision": "not_requested"
    }
  ]
}
```

schema_version versions the external JSON contract. policy_version versions
the rollout rules. registry_digest is SHA-256 over canonical, ordered feature
definitions. snapshot_digest identifies the complete effective runtime state.
Equivalent policies/configurations produce equal digests; material policy or
decision changes do not.

These identities deliberately remain separate from source SHA, artifact SHA-256,
runtime payload SHA-256, and future qualification-policy identities. An external
benchmark can compare /stats.rollout.registry_digest and snapshot_digest
between A1 passthrough and B Headroom arms without importing Headroom internals.
A mismatch makes the future experiment invalid; benchmark logic itself is out of
scope for runtime rollout.

## Evidence-backed graduation and rollback

Features progress from canary through beta toward stable only with linked
deterministic, integration, and benchmark evidence. Bake time is evidence, not
qualification by itself. Stable eligibility is followed by release
qualification before behavior becomes a stable default.

Every rollout-managed behavior must have a fast disable path. Operational
rollback uses HEADROOM_DISABLE_FEATURES; source rollback reverts the defining
change. The unsafe override is for diagnostics, not promotion or passing release
evidence.

Contributors should add named registry entries and tests for default behavior,
explicit request, channel blocking, disable precedence, unsafe behavior,
decision reasons, and provenance rather than reading rollout variables inside
implementation components. Python and Rust registries contain features relevant
to their own runtimes, but share channel ordering, precedence, decision reasons,
fail-closed invalid-input semantics, and deterministic identity semantics.
