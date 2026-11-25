---
title: "Configuration: Environment Variables (cont. 5)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Environment Variables (cont. 5)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-7.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-9.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Environment Variables (cont. 5).

## Environment Variables (cont. 5)

| Variable | Description | Default |
|----------|-------------|---------|
| HEADROOM_PREFIX_STATE_FILE | Path where the proxy saves its prefix-cache trackers as soon as it gets SIGINT or SIGTERM (so a stop that kills it before in-flight requests drain still keeps them), saves them again at the end of a graceful shutdown, and restores them on the next start (then deletes the file), so warm conversations replay the exact prefix the provider cached instead of re-writing it. The file holds conversation content: it is written 0600, capped at the 256 newest conversations and 64 MB, and only trackers still inside their cache lifetime are restored, with the retrieval (CCR) entries their markers point at, so those markers resolve even with HEADROOM_CCR_BACKEND=memory. Not supported with multiple workers; ignored in stateless mode (neither read nor written). | -- |
| HEADROOM_DEDUPE | Whole-conversation verbatim cross-turn dedup in the router (cache-safe, information-preserving via retrieval markers). Superseded-read drop + lossless folds run without it; this adds verbatim dedup. | off |
| HEADROOM_CACHE_TTL_LEARN | Append per-turn cache-outcome observations (provider, model, idle, hit/miss) to cache_ttl_observations.jsonl for the offline headroom-cache-ttl learner. Observation-only (no request-behavior change); respects HEADROOM_STATELESS; the log is size-bounded. | off |
| HEADROOM_KOMPRESS_ENDPOINT / HEADROOM_KOMPRESS_ENDPOINT_TOKEN | Offload ML compression (Kompress) to a remote endpoint instead of the local ONNX model — used by reasoning compaction and the router when set. | -- |
| HEADROOM_1M_MODEL | Fallback model that headroom wrap claude --1m targets when neither --model nor ANTHROPIC_MODEL is set. Accepts the id with or without the [1m] suffix (added when absent); an explicit --model / ANTHROPIC_MODEL always wins. See Claude 1M context window. | claude-opus-5 |

## Environment Variables (cont. 6)

For provider-only proxying, prefer HEADROOM_HTTP_PROXY over process-wide variables such as HTTP_PROXY, HTTPS_PROXY, ALL_PROXY, or NO_PROXY. HTTPX reads those global variables, but Headroom also passes them through to tool executions.
