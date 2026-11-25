---
title: "Security Model: The beacon is on by default (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: The beacon is on by default (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-8.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-10.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: The beacon is on by default (cont. 1).

## The beacon is on by default (cont. 1)

Alongside each report go resource attributes: a random per-install UUID, Headroom version,
OS type, CPU architecture, and — when known — install mode and detected stack.

The keys in the tally dictionaries are internal slugs, not free text: transform names are
truncated at the first colon before being counted, and sources are one of two literals.
Prompts, completions, file contents, tool results, and file paths are not in the
payload. The install id is a random UUID rather than a machine fingerprint, and resets
if you delete <config dir>/install_id.

Four controls switch it off, checked in this order:

```bash
HEADROOM_OFFLINE=1      # offline mode — disables all egress, not just the beacon
DO_NOT_TRACK=1          # the cross-tool convention, honoured
HEADROOM_BEACON=off     # also false / 0 / no / disable / disabled; =on keeps it on
HEADROOM_TELEMETRY=off  # same off-values; also what --no-telemetry sets
```

headroom telemetry names the setting that turned it off.

The destination can also be redirected with HEADROOM_TELEMETRY_ENDPOINT, which is
useful if you would rather terminate the reports at a receiver you control than block
them outright.

One asymmetry is worth knowing for policy purposes: HEADROOM_TELEMETRY is fail-*closed*
(an unrecognised value leaves it off), whereas the beacon is fail-*open* while the
default stands — an unrecognised HEADROOM_BEACON value uploads. If you are disabling it
by configuration management, assert one of the exact off-values above rather than
assuming a typo fails safe.

## Local telemetry and OpenTelemetry are separate

HEADROOM_TELEMETRY is a different switch, off by default and opt-in. It aggregates
stats locally for the in-process collector and the /stats and /v1/telemetry
endpoints, and sends nothing off-host. Enabling it does not authorise beacon upload; an
explicit HEADROOM_TELEMETRY=off does suppress the beacon, unless HEADROOM_BEACON=on.

Operational metrics are separate again: OpenTelemetry export
(HEADROOM_OTEL_METRICS_*) is opt-in and targets a collector you specify.

For a controlled fleet, set HEADROOM_BEACON=off (or DO_NOT_TRACK=1) via configuration
management, pin the package version, set HEADROOM_UPDATE_CHECK=off, and pre-provision
model assets rather than allowing runtime fetches. HEADROOM_OFFLINE=1 covers all four
at once where fully-offline operation is acceptable.

## Governed knobs

Two further environment variables are worth an explicit policy decision.
(HEADROOM_BEACON is the third, covered under The beacon.)

A note on where "the environment" comes from: settings.json is applied to the process
environment at startup with setdefault, so for any knob in the settings registry the
effective value may come from that file rather than from your shell. None of the three
knobs in this section are in that registry, but a fleet policy asserted purely by
inspecting exported environment variables is incomplete for the ones that are — see
The settings store.

HEADROOM_TLS_STRICT=0 relaxes certificate validation so Headroom can operate
behind a corporate TLS-inspecting proxy. It is narrowly scoped — it clears only the
RFC 5280 strict flag and does not disable verification wholesale — but it is still a
loosening of transport security and should be set deliberately rather than habitually.
See the README for details on scope and platform behavior.

HEADROOM_UPDATE_CHECK=off disables the daily PyPI version check. Recommended for
managed fleets, where upgrades should be driven by your own release process.

Neither is reachable through the admin endpoint or the settings routes; both are read
from the process environment only.
