---
title: "Security Model: The settings store"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: The settings store."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-4.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: The settings store.

## The settings store

The dashboard settings GUI persists a curated set of 64 knobs to
<workspace>/settings.json. Two of them are marked secret, and both are credential-shaped:
ANTHROPIC_TARGET_API_HEADERS and OPENAI_TARGET_API_HEADERS are free-form JSON header
maps merged into forwarded requests — the field's own help text gives
{"Api-Key": "..."} as the example. Anything you put there is written to disk in
plaintext. The GUI masks them on read (GET /settings returns a sentinel, not the
value), but that is a display control, not an at-rest one.

Where these two are *sent* is separately constrained: they are merged only after the
destination is known, and only for operator-designated hosts. See
The upstream is partly client-selectable.
That bounds the blast radius of the values; it does not change how they are stored.

Two further properties matter for policy:

- It is a second way environment knobs get set. settings_store.apply_to_environ runs
  at CLI startup and again when the app is constructed, using os.environ.setdefault. The
  precedence is shell export > settings.json > code default, so a stored value silently
  becomes the effective configuration on any host where the operator assumed the
  environment was the only input.
- The file is 0600 by construction, not by assertion. save() writes atomically via
  tempfile.mkstemp + os.replace, and inherits mkstemp's 0600. There is no explicit
  chmod, so treat the permission as a property of the current implementation rather than
  a guarantee.

HEADROOM_TLS_STRICT, HEADROOM_BEACON, HEADROOM_CCR_BACKEND, and HEADROOM_OFFLINE
are not in the registry — none of them can be set from this file or the routes that
write it.

## Logs

Two log paths, with very different sensitivity:

- <workspace>/logs/proxy.log — always on. A RotatingFileHandler (10 MB, 5 backups)
  is attached to the headroom logger when the app is created; there is no flag to
  suppress it, and it is written before configuration is otherwise applied. It carries
  INFO-level operational records, and — because the audit logger is a child of headroom
  and writes no file of its own — the structured admin audit stream lands here too. Audit
  events record the action, method, path, source IP, and status code of /admin/*,
  /cache/clear, and /stats/reset calls.

  Every record is one line: line breaks and other control characters in a message are
  escaped and traceback lines are indented, in proxy.log, on the proxy's stderr, and
  in uvicorn's own log lines. An application that embeds the proxy and configured the
  root logger before importing it keeps its own stderr formatter.

  Note the permission asymmetry: unlike copilot_auth.json, ccr_store.db, and
  settings.json, this file gets no explicit mode. Under a common 0002 umask it lands
  at 0664 — readable by every account on the host.
- The request log — opt-in, and content-bearing when you ask for it. --log-file
  ($HEADROOM_LOG_FILE) writes one JSON object per request. By default those objects hold
  metadata only. --log-messages ($HEADROOM_LOG_MESSAGES) adds full request and response
  message content to the same file *and* serves it on the live feed endpoint. Its own help
  text warns that it may log sensitive data; on this page's terms, it writes your prompts
  and completions to disk unencrypted, for as long as you keep the file.

## Logs (cont. 1)

Both HEADROOM_LOG_FILE and HEADROOM_LOG_MESSAGES are in the settings registry, which
means full message logging can be switched on — and its destination chosen — from the
settings surface described under
Local control surfaces. --stateless suppresses the request
log entirely (log_file is forced to None); it does not suppress proxy.log.
