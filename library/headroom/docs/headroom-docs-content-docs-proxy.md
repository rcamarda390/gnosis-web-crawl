---
title: "Proxy Server"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-2.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server.

The Headroom proxy is a standalone HTTP server that compresses all LLM traffic passing through it. Point any client at the proxy and get automatic context optimization.

Running a local OpenAI-compatible model? See [Local LLM prefill benchmarking](https://github.com/docs/local-llm-prefill) for a baseline-vs-optimized workflow that measures prompt-processing savings with the dashboard.

## Starting the proxy

```bash
# Basic usage
headroom proxy

# Deliberate public access, with the existing token protocol
HEADROOM_PROXY_TOKEN='replace-with-a-secret' headroom proxy --host 0.0.0.0 --port 8080
# Send `Authorization: Bearer replace-with-a-secret` or
# `X-Headroom-Proxy-Token: replace-with-a-secret` from the caller.

# With logging and budget
headroom proxy \
  --log-file /var/log/headroom.jsonl \
  --budget 100.0
```

Two telemetry switches exist. HEADROOM_TELEMETRY=on (or --telemetry) turns on local-only in-process usage stats that power your own /stats, /metrics, and dashboard — off by default, and nothing under this switch leaves the machine.

Separately, an anonymous usage beacon is on by default (opt-out). Once a session goes idle it POSTs a small summary of how compression behaved to a Headroom Labs collector.

Why it exists. Compression quality is the product. The beacon tells us when a release changes it — a ratio that regresses, a content type that starts getting skipped, a provider path that begins failing — across real workloads rather than only our own test corpus. That is the whole purpose; there is no other use.

What it sends. Counters and identifiers, never free text. The collector applies an allowlist server-side and drops everything else before storage ([deploy/beacon/worker.js](https://github.com/headroomlabs-ai/headroom/blob/main/deploy/beacon/worker.js)): token totals, compression ratios and rates, skip reasons, source and provider names, model ids, failure counts and status codes, and a routing summary. Alongside those, seven resource attributes: service name and version, install id, install mode, stack, OS type and CPU architecture. A typical event is about 2KB.

What it never sends. Your prompts, your completions, your code, file paths, file contents, environment variables, or anything else derived from request or response bodies. None of these are on the allowlist, so even if a future client sent one the collector would discard it.

## Starting the proxy (cont. 1)

The install id is a random UUID generated on first run and stored in your config directory. It is deliberately not derived from hostname, MAC address, or any hardware property — delete the file and you get a new one.

Disable it with HEADROOM_BEACON=off, HEADROOM_TELEMETRY=off (or --no-telemetry), the DO_NOT_TRACK=1 convention, or HEADROOM_OFFLINE=1 (which also disables update checks and license reporting). HEADROOM_BEACON=on keeps the beacon on even with local stats off. headroom telemetry names the setting that turned it off.
