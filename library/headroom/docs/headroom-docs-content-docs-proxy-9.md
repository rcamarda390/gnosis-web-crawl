---
title: "Proxy Server: Reversible compression (CCR) and lossless mode"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Reversible compression (CCR) and lossless mode."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-8.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-10.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Reversible compression (CCR) and lossless mode.

## Reversible compression (CCR) and lossless mode

By default Headroom stores originals so the model can recover them via headroom_retrieve. See [Reversible Compression](https://github.com/docs/ccr).

| Flag / env | Default | Effect |
|---|---|---|
| --no-ccr / HEADROOM_NO_CCR | CCR on | Disable retrieval markers and the injected headroom_retrieve tool. |
| --lossless / HEADROOM_LOSSLESS | false | Format-native lossless compaction only — no CCR marker, no retrieval tool. |
| --ccr-buffered-chat-streaming / HEADROOM_CCR_BUFFERED_CHAT_STREAMING | false | Answer headroom_retrieve on streaming /v1/chat/completions. A turn carrying a redeemable marker runs as stream: false upstream and is re-emitted as chat.completion.chunk frames, so its text arrives all at once; other turns keep their real stream |
| --ccr-inject-system-instructions / HEADROOM_CCR_INJECT_SYSTEM_INSTRUCTIONS | false | Append compressed context instructions to the system message listing active retrieval hashes (disabled under --no-ccr/--lossless; skipped in cache mode once prefix freezes). |
| --no-ccr-proactive-expansion | expansion on | Stop proactively re-expanding compressed content when the model appears to need it. |

## File-read handling

Coding agents re-read the same files repeatedly; these control how stale reads are handled without busting the prefix cache.

| Flag / env | Default | Effect |
|---|---|---|
| --no-read-lifecycle | lifecycle on | Stop replacing stale/superseded file reads with CCR markers. |
| --read-maturation / HEADROOM_READ_MATURATION | false | *(Beta)* Keep freshly-read files verbatim while in use, then compress them once the file quiesces, unless the provider cache already holds them. Requires HEADROOM_ROLLOUT_CHANNEL=beta (or dev). |
| --read-maturation-quiesce-turns | 5 | Turns of no change before a held read is admitted. |

## Reliability: timeouts, retries, limits

| Flag / env | Default | Effect |
|---|---|---|
| --request-timeout-seconds / HEADROOM_REQUEST_TIMEOUT | 300 | Upstream request timeout (seconds). |
| --connect-timeout-seconds | 10 | Upstream connect timeout (seconds). |
| --retry-max-attempts | 3 | Upstream retries on transient failure. |
| --limit-concurrency | 1000 | Concurrent connections before returning 503. |
| --rpm / --tpm | 60 / unlimited | Requests- and tokens-per-minute rate limits (disable with --no-rate-limit). |
| --budget / --budget-period | none / daily | Spend cap in USD per period; over-budget requests get 429. |
| --workers / HEADROOM_WORKERS | 1 | Uvicorn worker processes. |

## Tool search and MCP

Defers large tool schemas so they don't sit in every request. See [MCP](https://github.com/docs/mcp).

| Env | Scope | Effect |
|---|---|---|
| HEADROOM_TOOL_SEARCH | proxy (server-side) | Defer MCP/system tool schemas behind a search_tools tool. On by default for Anthropic requests carrying enough tools to be worth it; set HEADROOM_TOOL_SEARCH=0 to opt out. |
| ENABLE_TOOL_SEARCH | client (Claude Code) | Keep Claude Code's own deferred tool-loading active behind a custom base URL ([issue #746](https://github.com/headroomlabs-ai/headroom/issues/746)). Set automatically by headroom wrap. |

## Cost-aware model routing

Rewrite the upstream model per request — for example, send small, tool-free calls to a cheaper model. Opt-in and off by default. Configure with HEADROOM_MODEL_ROUTER_ENABLED plus HEADROOM_MODEL_ROUTES; see [Cost-aware model routing](https://github.com/docs/configuration#cost-aware-model-routing).
