---
title: "Security Model: Local control surfaces"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Security Model: Local control surfaces."
relates_to: ["headroom-docs-content-docs-security-model", "headroom-docs-content-docs-security-model-4", "headroom-docs-content-docs-security-model-6"]
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Security Model: Local control surfaces.

## Local control surfaces

The proxy exposes HTTP routes beyond the provider-shaped ones. The sensitive ones —
`/admin/*`, `/debug/*`, `/cache/clear`, `/stats/reset`, `/settings*`, `/transformations/feed`,
`/v1/feedback*`, `/v1/telemetry*`, `/v1/toin/*`, and the content-bearing `/v1/retrieve*`
family — are guarded by `require_loopback`, which enforces two independent conditions:

1. The client address must be a loopback IP.
2. The inbound `Host:` header must also name loopback.

The second gate is what defeats DNS rebinding, where a remote page resolves an
attacker-controlled hostname to `127.0.0.1` so the browser connects locally while the
page origin stays remote. The IP check alone passes in that scenario; the `Host:` check
does not. Guarded routes return **404**, not 403, so they are indistinguishable from
absent routes to a scanner.

A third gate, `require_same_origin`, sits on the mutating routes (`/admin/runtime-env`,
`/cache/clear`, `/stats/reset`, `/settings`, `/settings/apply`). It defends a different
attack: a plain CSRF, where a remote page's script posts a "simple" request straight at
`http://127.0.0.1:<port>`. Both loopback gates pass in that case — the browser really is
connecting to loopback and really does send a loopback `Host:` — but the `Origin:` header
still names the attacker's page, and that is what this gate rejects. Requests with no
`Origin` at all (CLI tools, curl) pass, which is the intended behaviour for a
locally-driven surface.

## The two CIDR allowlists

Two environment variables can extend this beyond loopback. Both default to empty, so the
default posture is the one described above — but an operator who sets either has changed
the boundary and should say so in their own threat model.

| Variable | Effect |
|---|---|
| `HEADROOM_PROXY_TRUSTED_DASHBOARD_CLIENT_CIDRS` | Peers in these CIDRs reach `/settings`, `/settings/schema`, `/dashboard/settings`, and the settings *writes* **without being on loopback** — and additionally see the fields `/stats` and `/stats-lifetime` otherwise withhold from network callers (per-request ids, providers, models, errors, project names, backend config). Added so the settings UI works behind a reverse proxy. |
| `HEADROOM_PROXY_TRUSTED_GATEWAY_CIDRS` | Peers in these CIDRs are trusted to supply `X-Forwarded-*` headers, which is what makes the client IP the *forwarded* one rather than the gateway's. |

Both parse strictly: a malformed CIDR raises at startup rather than silently emptying the
allowlist. Note the interaction — trusting a gateway for `X-Forwarded-For` means the
dashboard CIDR check is applied to a client-supplied header, so the two must be configured
together and pointed at infrastructure you control.

## What `POST /admin/runtime-env` can change

`headroom wrap` hot-syncs settings to a running proxy through this route. It does not
accept arbitrary environment variables — writes are restricted to a hardcoded allowlist
(`RUNTIME_ENV_KNOBS`), currently:

| Knob | Purpose |
|---|---|
| `HEADROOM_OUTPUT_SHAPER` | Master switch for output-token shaping |
| `HEADROOM_VERBOSITY_LEVEL` | Verbosity steering level |
| `HEADROOM_EFFORT_ROUTER` | Lower effort on mechanical continuations |
| `HEADROOM_MECHANICAL_EFFORT` | Effort value for those continuations |
| `HEADROOM_VERBOSITY_AUTOTUNE` | AIMD verbosity controller state |
| `HEADROOM_OUTPUT_HOLDOUT` | Output-shaping holdout fraction |
| `HEADROOM_INTERCEPT_READ_MIN_CHARS` | ast-grep read-interception threshold |

Keys outside this list are ignored, and `/admin/upstream` is read-only — there is no
write route on the admin surface, specifically so a caller cannot redirect
credential-bearing traffic through it.
