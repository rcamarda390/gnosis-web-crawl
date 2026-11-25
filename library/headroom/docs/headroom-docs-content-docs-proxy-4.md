---
title: "Proxy Server: Savings profiles"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Savings profiles."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-3.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-5.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Savings profiles.

## Savings profiles

HEADROOM_SAVINGS_PROFILE selects a named profile that seeds Headroom's whole compression posture — proxy mode, keep-ratio, which messages are compressed, and force_kompress — at proxy startup. It is read by headroom proxy and by the headroom wrap subprocesses. When unset, the default profile is coding.

| Profile | Target savings | Mode | Notes |
|---------|----------------|------|-------|
| coding | ~50% of new input tokens (emergent) | cache | Default. Delta-only compression at ~0 prefix-cache busts; never lossy-compresses file reads. Whole-request and lifetime ratios are much lower in cache mode. |
| balanced | ~70% of new input tokens | token | Moderate compression with structural compaction. |
| agent-90 | ~90% of new input tokens | token | Aggressive; pins a 0.10 keep-ratio and forces Kompress. |
| general | ~60% of new input tokens (emergent) | token | Non-coding workloads. |

An unrecognized HEADROOM_SAVINGS_PROFILE value logs a warning and falls back to coding (the same default an unset variable resolves to) — the proxy never fails to start over a bad profile name. balanced is used only as a last-resort fallback when the runtime has no coding entry at all (old-runtime/new-client version skew). See headroom/agent_savings.py for each profile's full set of knobs.

Because the default coding profile uses cache mode (and the proxy's own default mode is also cache), Headroom runs in cache mode out of the box. For a direct headroom proxy invocation, mode precedence is --mode > HEADROOM_MODE > the cache default. The selected HEADROOM_SAVINGS_PROFILE does not provide a third-level mode fallback after startup; wrapped launches may seed HEADROOM_MODE before starting the proxy. To run token mode, pass --mode token or set HEADROOM_MODE=token:

```bash
# Aggressive ~90% token-savings profile
HEADROOM_SAVINGS_PROFILE=agent-90 headroom proxy --port 8787
```

## Optional features

| Option | Default | Description |
|--------|---------|-------------|
| --memory | false | Enable persistent user memory and provider-appropriate memory tools. In --mode cache, automatic context injection is skipped only for Anthropic /v1/messages to preserve prefix stability; OpenAI chat/responses and Gemini append memory to the live-zone tail. Use --mode token for automatic memory context on the Anthropic path. |
| --memory-db-path | {cwd}/.headroom/memory.db | Override the memory SQLite path |
| --no-memory-tools | false | Disable automatic memory tool injection |
| --no-memory-context | false | Disable automatic memory context injection |
| --memory-top-k | 10 | Number of memories to inject as context |
| --learn | false | Enable live traffic learning; implies --memory |
| --no-learn | false | Explicitly disable traffic learning |
| --min-evidence | 5 | Minimum observations before a learned pattern is persisted; 1 saves the first sighting |
| --codex-wire-debug | false | Write local Codex wire snapshots and matching proxy log traces |
| HEADROOM_COMPRESS_PASSTHROUGH | 0 | Also compress custom proxy paths that fall through to the catch-all handler (OpenAI Responses-shaped bodies, path ends in /responses). No --compress-passthrough flag on headroom proxy; the direct module entry point (python -m headroom.proxy.server) does accept one |

```bash
headroom proxy --memory
headroom proxy --learn --min-evidence 3
headroom proxy --codex-wire-debug
HEADROOM_COMPRESS_PASSTHROUGH=1 headroom proxy
```

Live learning includes observations received while a save is queued or in flight.
A pattern is marked as saved only after its evidence total is persisted. A full
queue, failed save or cancellation retains the accumulated evidence for the next
sighting and the shutdown snapshot.
