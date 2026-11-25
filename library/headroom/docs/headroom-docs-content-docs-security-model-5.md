---
title: "Security Model: Local control surfaces"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: Local control surfaces."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-4.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-6.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: Local control surfaces.

## Local control surfaces

The proxy exposes HTTP routes beyond the provider-shaped ones. The sensitive ones —
/admin/*, /debug/*, /cache/clear, /stats/reset, /settings*, /transformations/feed,
/v1/feedback*, /v1/telemetry*, /v1/toin/*, and the content-bearing /v1/retrieve*
family — are guarded by require_loopback, which enforces two independent conditions:

1. The client address must be a loopback IP.
2. The inbound Host: header must also name loopback.

The second gate is what defeats DNS rebinding, where a remote page resolves an
attacker-controlled hostname to 127.0.0.1 so the browser connects locally while the
page origin stays remote. The IP check alone passes in that scenario; the Host: check
does not. Guarded routes return 404, not 403, so they are indistinguishable from
absent routes to a scanner.

A third gate, require_same_origin, sits on the mutating routes (/admin/runtime-env,
/cache/clear, /stats/reset, /settings, /settings/apply). It defends a different
attack: a plain CSRF, where a remote page's script posts a "simple" request straight at
http://127.0.0.1:<port>. Both loopback gates pass in that case — the browser really is
connecting to loopback and really does send a loopback Host: — but the Origin: header
still names the attacker's page, and that is what this gate rejects. Requests with no
Origin at all (CLI tools, curl) pass, which is the intended behaviour for a
locally-driven surface.

## Local control surfaces (cont. 1)

The provider routes (/v1/messages, /v1/chat/completions, /v1/responses, the
passthrough) add operator credentials to what they forward, so every HTTP request goes
through the same browser check in the security gate before routing: a request whose
Origin is not a loopback page, an origin listed in HEADROOM_WS_ORIGINS /
HEADROOM_CORS_ORIGINS, or (for a non-loopback caller) the proxy's own address is
refused with 403. A cross-site subresource load, which carries no Origin, is
refused by Sec-Fetch-Site: cross-site unless it is a top-level navigation. Requests
with no Origin (SDKs, coding agents, curl) are unaffected.

A reverse proxy on the same host that forwards a public hostname to 127.0.0.1 needs the
page's origin (https://name) listed in HEADROOM_WS_ORIGINS: the proxy sees a loopback
peer with a non-loopback Host, which is indistinguishable from a re-pointed hostname.
Only http, https, ws and wss origins can be listed. Pages that send an app scheme (such as
tauri://localhost) or Origin: null (sandboxed iframes, file:// pages) are always
refused; a desktop app should call the proxy from its native side, which sends no Origin.

## The two CIDR allowlists

Two environment variables can extend this beyond loopback. Both default to empty, so the
default posture is the one described above — but an operator who sets either has changed
the boundary and should say so in their own threat model.

| Variable | Effect |
|---|---|
| HEADROOM_PROXY_TRUSTED_DASHBOARD_CLIENT_CIDRS | Peers in these CIDRs reach /settings, /settings/schema, /dashboard/settings, and the settings *writes* without being on loopback — and additionally see the fields /stats and /stats-lifetime otherwise withhold from network callers (per-request ids, providers, models, errors, project names, backend config). Added so the settings UI works behind a reverse proxy. A caller holding HEADROOM_PROXY_TOKEN sees those /stats fields too, but none of the settings routes; see What the proxy token unlocks. |
| HEADROOM_PROXY_TRUSTED_GATEWAY_CIDRS | Peers in these CIDRs are trusted to supply X-Forwarded-* headers, which is what makes the client IP the *forwarded* one rather than the gateway's. |

Both parse strictly: a malformed CIDR raises at startup rather than silently emptying the
allowlist. Note the interaction — trusting a gateway for X-Forwarded-For means the
dashboard CIDR check is applied to a client-supplied header, so the two must be configured
together and pointed at infrastructure you control.
