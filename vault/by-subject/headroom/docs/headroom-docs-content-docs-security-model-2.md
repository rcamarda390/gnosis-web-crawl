---
title: "Security Model: The upstream is partly client-selectable (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Security Model: The upstream is partly client-selectable (cont. 1)."
relates_to: ["headroom-docs-content-docs-security-model", "headroom-docs-content-docs-security-model-3"]
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Security Model: The upstream is partly client-selectable (cont. 1).

## The upstream is partly client-selectable (cont. 1)

**What may ride along with it.** The operator's own `*_extra_headers` secrets — the two
credential-shaped maps in [the settings store](#the-settings-store) — travel only to a
host the operator designated. Designated means one of the resolved provider API targets
(`ANTHROPIC_TARGET_API_URL`, `OPENAI_TARGET_API_URL`, and the Gemini/Vertex/Bedrock/Cloud
Code equivalents), the default `api.anthropic.com` / `api.openai.com`, or a host listed
in `HEADROOM_UPSTREAM_ALLOWED_HOSTS`. Matching is exact equality on the *parsed*
hostname, never the URL string, so neither
`https://api.anthropic.com@evil.example` nor `https://api.anthropic.com.evil.example`
matches. An undesignated destination is still proxied — it simply does not receive those
headers — and the drop is warned once per host rather than once per request.

Read the pair for what it is: it stops a client redirecting the *operator's* stored
credentials to a host of its choosing, and it stops the proxy being used as an SSRF
pivot into the local network. Neither guard authenticates the caller. They constrain
what a request can reach and what it carries, not who is allowed to make one — the same
boundary described under [Local control surfaces](#local-control-surfaces).

## Data at rest

Most state lives under the workspace directory — `~/.headroom` by default, relocatable
with `$HEADROOM_WORKSPACE_DIR`. **The workspace is not exhaustive**, and an inventory
that assumes it is will miss files: the memory store defaults to a *project-local* path,
and both the memory store and the Copilot token can be relocated independently. The
`Path` column below states where each item actually resolves.

## Data at rest (cont. 1)

| What | Path | Contents | Retention | Encrypted | Permissions |
|---|---|---|---|---|---|
| Copilot OAuth token | `<workspace>/copilot_auth.json`, or `$HEADROOM_COPILOT_AUTH_FILE` | GitHub Copilot OAuth **refresh token**, plaintext JSON | Until you delete it | No | `0600`, best-effort |
| CCR cache | `<workspace>/ccr_store.db` (SQLite) | **Pre-compression originals**: tool outputs, file contents, retrieved chunks | 30 min default (`HEADROOM_CCR_TTL_SECONDS`), lazily purged | No | `0600` |
| Memory store | **Project-local by default** — see [Memory store paths](#memory-store-paths) | Extracted cross-session memories | Until deleted | No | Inherits umask |
| Memory exports | `<workspace>/memories/` | Markdown exports of the above | Until deleted | No | Inherits umask |
| Install ID | `<config dir>/install_id` | Random UUID identifying the install to the beacon | Until deleted | No | `0600`, best-effort |
| Savings tracker | `<workspace>/proxy_savings.json` | Aggregate token/cost counters — no prompt content | Until deleted | No | Inherits umask |
| License cache | `<workspace>/license_cache.json` | Cached license envelope | Per envelope | No | Inherits umask |
| Settings store | `<workspace>/settings.json`, or `$HEADROOM_SETTINGS_PATH` | Dashboard-managed knob values — **including two header maps that carry credentials**, see [The settings store](#the-settings-store) | Until deleted | No | `0600`, inherited from `mkstemp` |
| Proxy log | `<workspace>/logs/proxy.log` + 5 rotations | INFO-level operational log, always on; carries the admin audit stream | 10 MB × 5 backups, then rotated out | No | Inherits umask |
| Request log | Opt-in, `--log-file` / `$HEADROOM_LOG_FILE` | JSONL per-request records; **full request and response content** when `--log-messages` is on | Until deleted | No | Inherits umask |

The config directory is `$HEADROOM_CONFIG_DIR`, else `$HEADROOM_WORKSPACE_DIR/config`,
else `~/.headroom/config`.

## Data at rest (cont. 2)

**Nothing Headroom writes is encrypted at rest.** Confidentiality of everything above
rests on filesystem permissions and on the security of the account the proxy runs as.
