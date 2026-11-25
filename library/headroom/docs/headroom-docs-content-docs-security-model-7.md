---
title: "Security Model: What POST /settings can change"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: What POST /settings can change."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-6.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-8.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: What POST /settings can change.

## What POST /settings can change

The settings routes are the wider surface, and they should be read as part of the same
threat model as /admin/* rather than as a separate UI concern. POST /settings
validates against the 64-field registry described under
The settings store and writes the result to disk;
POST /settings/apply does the same and then restarts the proxy so the values take
effect (self-restarting on service deployments, returning the host command under Docker).

That combination has consequences worth stating plainly:

- The upstream URL *can* be changed through this surface. ANTHROPIC_TARGET_API_URL
  and OPENAI_TARGET_API_URL are in the registry. /admin/upstream remains read-only,
  but a caller who reaches /settings can still repoint credential-bearing traffic at a
  destination of their choosing and restart the proxy to apply it. If you are relying on
  the admin surface being read-only, this is the path that gets around it.
- Full message logging can be switched on. HEADROOM_LOG_MESSAGES and
  HEADROOM_LOG_FILE are both in the registry, so the same caller can start writing your
  prompts and completions to a file path they choose.
- Credential-shaped values can be written. The two *_TARGET_API_HEADERS maps are
  stored here in plaintext.

What is *not* reachable, verified against both the runtime-env allowlist and the settings
registry: HEADROOM_TLS_STRICT, HEADROOM_BEACON, HEADROOM_CCR_BACKEND, and
HEADROOM_OFFLINE. TLS verification in particular cannot be relaxed over HTTP; it is read
from the process environment at startup only.

All of these calls are audited. /admin/*, /cache/clear, and /stats/reset emit a
structured event carrying action, method, path, source IP, and status; /admin/runtime-env,
POST /settings, and POST /settings/apply add their own with the *changed keys* — keys
only, deliberately, so a secret's value never reaches the log. The audit stream is a
logger, not a file of its own, so in a default install it lands in
<workspace>/logs/proxy.log.

## Residual risk

The loopback and same-origin gates are an effective boundary against remote and
browser-based attackers. They are not a boundary against local ones. Any process that can
bind a loopback socket as your user can flip the ten runtime knobs, write the 64
settings and restart the proxy to apply them, read /v1/retrieve*, and reach the debug
routes. There is no token, no mTLS, and no per-caller authorization — the guards
distinguish *where a request came from*, not *who sent it*.

For single-user developer machines — the intended deployment — this is proportionate.
For shared build boxes, multi-user jump hosts, or anywhere untrusted local code runs,
it is not, and Headroom should not be deployed there without additional isolation.
