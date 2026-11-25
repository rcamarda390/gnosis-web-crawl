---
title: "Security Model: Network egress"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Security Model: Network egress."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-7.md
  - by-subject/headroom/docs/headroom-docs-content-docs-security-model-9.md
---

# Security Model

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/security-model.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Security Model: Network egress.

## Network egress

Beyond your configured LLM providers, Headroom may contact:

| Destination | Purpose | Default | Disable / pre-provision |
|---|---|---|---|
| headroom-beacon.headroom-beacon.workers.dev | Anonymous session summaries to Headroom Labs | On — see The beacon | HEADROOM_BEACON=off, HEADROOM_TELEMETRY=off, DO_NOT_TRACK=1, or HEADROOM_OFFLINE |
| pypi.org | Daily version check for update notices | On | HEADROOM_UPDATE_CHECK=off; also skipped in --stateless, in CI, and from source checkouts |
| huggingface.co | Downloads models for the optional ML compression paths | On first use of those features | Pre-provision the model cache, or leave the features disabled |
| app.headroomlabs.ai | License validation and usage reporting | Only with a license key configured | Omit the license key |
| api.anthropic.com | Subscription usage poll (/api/oauth/usage) for the quota panel; sends your Claude OAuth token as a bearer credential | On, but it only polls when a token is found (CLAUDE_CODE_OAUTH_TOKEN or the Claude credentials file); every 300 s | HEADROOM_NO_SUBSCRIPTION_TRACKING=1 or HEADROOM_OFFLINE |
| api.github.com | GitHub Copilot quota poll (/copilot_internal/user); sends a GitHub token as a bearer credential | On, but it only polls when one of GITHUB_COPILOT_GITHUB_TOKEN, GITHUB_TOKEN, COPILOT_GITHUB_TOKEN or GITHUB_COPILOT_API_TOKEN is set; every 60 s | No dedicated switch found. Unset those variables, or use HEADROOM_OFFLINE |
| mobile.events.data.microsoft.com | ONNX Runtime's own usage telemetry to Microsoft (ORT 1.31+ on Linux and macOS): hashed device id, model file and graph names, model hashes, execution providers, hardware ids | Off: importing headroom sets ORT_DISABLE_TELEMETRY=1 unless it is already set | Leave ORT_DISABLE_TELEMETRY unset or 1; setting it to 0 turns ORT's telemetry back on |

## The beacon is on by default

This is the one egress path that is enabled by default whatever credentials you have, so it
warrants its own treatment. It is governed by HEADROOM_BEACON and is opt-out
(BEACON_DEFAULT_ON = True). Session summaries are POSTed to
https://headroom-beacon.headroom-beacon.workers.dev/v1/logs, currently a Cloudflare
workers.dev address.

Payload class: counters and identifiers, no content. Each report is a cumulative
snapshot — not a delta — carrying:

- Session: a random id, a sequence number, duration, turn count, and whether this is
  the final report for the session.
- Tokens: original, attempted, input, output, saved, tool-saved, cache read/write, and
  uncached counts, plus derived percentages (saved, eligible, yield, all-layers variants,
  cache-read, latency overhead).
- Compression: transform and skip tallies keyed by transform slug, a per-strategy
  breakdown (strategy, event count, tokens in, tokens out), aggregate and per-turn
  latency/overhead in milliseconds, passthrough turns, and response-cache hits.
- Context: request sources (proxy / mcp), the sorted provider and model names seen,
  a failure count, and those failures split by HTTP status code.
- Schema v2 additions (schema_version: 2, additive over v1): quality (tokens re-read
  because compression removed them), hist (fixed-bucket distributions), shapes (content
  type and strategy counts, plus a bucketed structural descriptor per tool output: field
  count rounded down to a power of two, nesting depth and shape-flag letters, never field
  names or TOIN's structure hash), cache (prompt-cache hit rate by gap since the previous
  turn), trajectory, clients (harness name and turn count), errors (4xx counts by
  status), strata (output-shaper A/B arm and request features), and config (the values
  of 15 allow-listed HEADROOM_* variables, each reduced to a short slug; the list is
  _CONFIG_ENV_KEYS in headroom/telemetry/session.py). headroom telemetry --show prints
  the exact payload.
