---
title: "Configuration: Environment Variables (cont. 3)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Environment Variables (cont. 3)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-6.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-8.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Environment Variables (cont. 3).

## Environment Variables (cont. 3)

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_MAGIKA_INIT_TIMEOUT_SECS | Upper bound (integer seconds, > 0) on magika's one-time ONNX session init in the Rust detection chain. On timeout the init error is cached and detection uses the non-ML fallback tiers for the rest of the process; a warning is logged. Safety net for environments where the dylib pin above does not apply. | 5 |
| HEADROOM_REQUEST_TIMEOUT | Request timeout in seconds | 300 |
| HEADROOM_BETA_HEADER_STICKY | Controls per-session anthropic-beta / OpenAI-Beta re-echo. enabled (default): the proxy unions beta tokens across turns within a session — if the client sends a token in turn N and omits it in turn N+1, the proxy re-injects it to preserve prefix-cache stability. disabled: the client's value is forwarded verbatim with no accumulation. Any other value raises at request time. See [Session Beta Header Tracking](https://github.com/docs/configuration#session-beta-header-tracking). | enabled |
| HEADROOM_BETA_TRACKER_MAX_SESSIONS | LRU capacity of the in-memory session beta tracker. Once full, the oldest session entry is evicted. | 1000 |
| HEADROOM_PROXY_BETA_HEADER_STICKY | Rust proxy: same per-conversation beta-token union as HEADROOM_BETA_HEADER_STICKY, applied to anthropic-beta / openai-beta on the intercepted /v1/messages, /v1/chat/completions, and /v1/responses routes. Requires the compression interceptor (HEADROOM_PROXY_COMPRESSION=1) — with it off the Rust proxy is a strict byte-pipe and this flag has no effect (startup warns). Unlike the Python tracker (keyed on model + system prompt), sessions are keyed per conversation, shared with the cache-drift detector — parallel conversations never inherit each other's tokens. enabled default; disabled forwards the client value verbatim and keeps no state. Tracker capacity is fixed at 1000 sessions. | enabled |

## Environment Variables (cont. 4)

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_LIVE_ZONE_DISABLE_ARMS | Rust proxy live-zone dispatcher: comma-separated content types whose compression arm is forced to a no-op, e.g. source_code,plain_text. Names are accepted in either the log-tag spelling (json_array, source_code, search, build, diff, html, text) or the natural spelling (search_results, build_output, git_diff, plain_text). Read once, on the first dispatch of the process, so a running proxy's behaviour cannot change mid-flight; unknown names are logged and ignored rather than failing the request. Shipped as the rollback switch for the SourceCode → CodeAwareCompressor and PlainText → Kompress arms, but applies to every arm. | -- |
| HEADROOM_MODEL_ROUTER_ENABLED | Enable cost-aware model routing. 1/true/yes/on/enabled turns it on and requires HEADROOM_MODEL_ROUTES. See [Cost-aware model routing](https://github.com/docs/configuration#cost-aware-model-routing). | off |
| HEADROOM_MODEL_ROUTES | JSON array of ordered routing rules for cost-aware model routing (schema below). | -- |
| HEADROOM_THINKING_COMPACT | Compact plain-text reasoning that models re-send every turn (Kimi/GLM/DeepSeek reasoning_content / inline <think>): Kompress it on warm turns, drop it on cold turns. No-op for Claude/Codex/OpenAI (encrypted reasoning). See Cold-prefix hook. | off |
| HEADROOM_THINKING_COMPACT_KEEP_LAST | Most-recent assistant turns whose reasoning is left intact (the active reasoning the model still uses). Only applies with HEADROOM_THINKING_COMPACT. | 1 |
| HEADROOM_COLD_RECOMPACT | On a confirmed-cold turn (idle past the real cache TTL), recompact the whole prefix — cross-turn dedupe + superseded-read drop + lossless folds — instead of forwarding a byte-identical prefix to a dead cache. Warm turns unchanged. Pair with HEADROOM_DEDUPE. See Cold-prefix hook. | off |
