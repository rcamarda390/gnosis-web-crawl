---
title: "Security Model: What the proxy token unlocks"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: What the proxy token unlocks."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-5.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-7.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: What the proxy token unlocks.

## What the proxy token unlocks

With HEADROOM_PROXY_TOKEN set, a non-loopback caller that presents the token
(X-Headroom-Proxy-Token or Authorization: Bearer) can use the provider routes and the
read-only operator routes (/stats-history, /quota, /subscription-window, /metrics).
It also sees the per-request metadata that /stats and /stats-lifetime withhold from other
network callers, the same fields a dashboard CIDR peer sees:

| Endpoint | Fields a token holder also sees |
|---|---|
| /stats (and /stats?cached=1) | recent_requests and request_logs: request ids, timestamps, providers, models, token counts, transforms applied, tags, error text. Never prompt or response content. Plus config: backend and savings profile; savings.per_project and persistent_savings.projects (per-project savings); and the provider quota sections (the same data as /quota). |
| /stats-lifetime | projects (per-project savings) and persistence.error |

That is what a dashboard behind an authenticating reverse proxy needs. The reverse proxy
adds the token after its own sign-in, then reaches /stats with a domain Host: from a
peer outside any dashboard CIDR, which the CIDR rule never admits.

The token opens nothing else in this section. /settings, /settings/schema,
/dashboard/settings and the settings writes still need loopback or a dashboard CIDR peer.
The require_loopback routes (/admin/*, /debug/*, /cache/clear, /stats/reset,
/transformations/feed, /v1/retrieve* and the rest listed above) still need loopback.

The token is one shared secret, not a per-caller identity. Every holder sees the request
metadata of every caller on that proxy: which models they use, their error text, their
project names. If you hand the token to several clients that should not see each other's
traffic metadata, run one proxy per client.

## What POST /admin/runtime-env can change

headroom wrap hot-syncs settings to a running proxy through this route. It does not
accept arbitrary environment variables — writes are restricted to a hardcoded allowlist
(RUNTIME_ENV_KNOBS), currently:

| Knob | Purpose |
|---|---|
| HEADROOM_OUTPUT_SHAPER | Master switch for output-token shaping |
| HEADROOM_VERBOSITY_LEVEL | Verbosity steering level |
| HEADROOM_VERBOSITY_AUTOTUNE | AIMD verbosity controller state |
| HEADROOM_OUTPUT_HOLDOUT | Output-shaping holdout fraction |
| HEADROOM_INTERCEPT_READ_MIN_CHARS | ast-grep read-interception threshold |
| HEADROOM_VERIFY_TRUNCATION_ON_DISK | Verify ast-grep Read truncation against disk when no client banner is found. Always returns UNKNOWN on Windows, where dir_fd / O_NOFOLLOW support is unavailable. |
| HEADROOM_VERIFY_TRUNCATION_MAX_BYTES | Max on-disk file size (bytes) the disk-verify fallback will read |
| HEADROOM_DEFERRED_TOOL_AFFINITY | Keep defer_loading tools out of the Anthropic prefix-tracker lineage key (default on; 0 counts them again) |
| HEADROOM_WEB_SEARCH_HISTORY | Drop web_search_call history from a Responses request that declares no web_search tool (default on; 0 disables) |
| HEADROOM_BUFFERED_UPSTREAM_STREAM | Send buffered CCR requests (and their continuations) upstream as stream: true and fold the reply (default on; 0 sends stream: false) |

Keys outside this list are ignored, and /admin/upstream is read-only — there is no
write route on the admin surface, specifically so a caller cannot redirect
credential-bearing traffic through it.
