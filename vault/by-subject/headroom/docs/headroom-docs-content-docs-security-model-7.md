---
title: "Security Model: The beacon is on by default"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Security Model: The beacon is on by default."
relates_to: ["headroom-docs-content-docs-security-model", "headroom-docs-content-docs-security-model-6", "headroom-docs-content-docs-security-model-8"]
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Security Model: The beacon is on by default.

## The beacon is on by default

This is the one egress path that is enabled without any action from you, so it warrants
its own treatment. It is governed by `HEADROOM_BEACON` and is **opt-out**
(`BEACON_DEFAULT_ON = True`). Session summaries are POSTed to
`https://headroom-beacon.headroom-beacon.workers.dev/v1/logs`, currently a Cloudflare
`workers.dev` address.

**Payload class: counters and identifiers, no content.** Each report is a cumulative
snapshot — not a delta — carrying:

- **Session**: a random id, a sequence number, duration, turn count, and whether this is
  the final report for the session.
- **Tokens**: original, attempted, input, output, saved, tool-saved, cache read/write, and
  uncached counts, plus derived percentages (saved, eligible, yield, all-layers variants,
  cache-read, latency overhead).
- **Compression**: transform and skip tallies keyed by transform slug, a per-strategy
  breakdown (`strategy`, event count, tokens in, tokens out), aggregate and per-turn
  latency/overhead in milliseconds, passthrough turns, and response-cache hits.
- **Context**: request sources (`proxy` / `mcp`), the sorted provider and model names seen,
  a failure count, and those failures split by HTTP status code.

Alongside each report go resource attributes: a random per-install UUID, Headroom version,
OS type, CPU architecture, and — when known — install mode and detected stack.

The keys in the tally dictionaries are internal slugs, not free text: transform names are
truncated at the first colon before being counted, and sources are one of two literals.
Prompts, completions, file contents, tool results, and file paths are **not** in the
payload. The install id is a random UUID rather than a machine fingerprint, and resets
if you delete `<config dir>/install_id`.

Three controls switch it off, checked in this order:

## The beacon is on by default (cont. 1)

```bash
HEADROOM_OFFLINE=1     # offline mode — disables all egress, not just the beacon
DO_NOT_TRACK=1         # the cross-tool convention, honoured
HEADROOM_BEACON=off    # also false / 0 / no / disable / disabled
```

The destination can also be redirected with `HEADROOM_TELEMETRY_ENDPOINT`, which is
useful if you would rather terminate the reports at a receiver you control than block
them outright.

One asymmetry is worth knowing for policy purposes: `HEADROOM_TELEMETRY` is fail-*closed*
(an unrecognised value leaves it off), whereas the beacon is fail-*open* while the
default stands — an unrecognised `HEADROOM_BEACON` value uploads. If you are disabling it
by configuration management, assert one of the exact off-values above rather than
assuming a typo fails safe.

## Local telemetry and OpenTelemetry are separate

`HEADROOM_TELEMETRY` is a **different switch**, off by default and opt-in. It aggregates
stats locally for the in-process collector and the `/stats` and `/v1/telemetry`
endpoints, and sends nothing off-host. Enabling it does not authorise beacon upload, and
disabling it does not suppress the beacon — the two are deliberately independent.

Operational metrics are separate again: OpenTelemetry export
(`HEADROOM_OTEL_METRICS_*`) is opt-in and targets a collector you specify.

For a controlled fleet, set `HEADROOM_BEACON=off` (or `DO_NOT_TRACK=1`) via configuration
management, pin the package version, set `HEADROOM_UPDATE_CHECK=off`, and pre-provision
model assets rather than allowing runtime fetches. `HEADROOM_OFFLINE=1` covers all four
at once where fully-offline operation is acceptable.
