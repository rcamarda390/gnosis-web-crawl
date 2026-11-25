---
title: "Reduce AI token spend without changing your applications: Step 6: Verify end-to-end compression"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reduce AI token spend without changing your applications: Step 6: Verify end-to-end compression."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-reduce-aperture-token-costs-with-tsheadroom-5.md
---

# Reduce AI token spend without changing your applications

> Source: https://tailscale.com/docs/solutions/reduce-aperture-token-costs-with-tsheadroom.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reduce AI token spend without changing your applications: Step 6: Verify end-to-end compression.

## Step 6: Verify end-to-end compression

Now watch tsheadroom compress a real request as it flows through Aperture. The -v flag that the deployment sets logs one summary line per request, which is where the savings appear.

1. Stream the logs with docker compose logs -f.
2. Make a real LLM call through your Aperture endpoint, using an Anthropic model so it matches the anthropic/** grant you scoped in Step 5, that includes a substantial tool result, or run a coding-agent session that does.
3. Find a log line ending in -> modify with out_bytes smaller than in_bytes. That line confirms compression is running.

A worker's first served request (cold=true) and a later one (cold=false) appear as follows. The cold=true flag marks the worker's first served request, not a slow one.

```text
request in_msgs=4 in_bytes=47227 out_bytes=24885 wire_bytes=47227 dur_ms=48 read_ms=2 write_ms=1 worker_ms=42 slot=0 cold=true model_limit=200000 -> modify
request in_msgs=4 in_bytes=47227 out_bytes=24885 wire_bytes=47227 dur_ms=12 read_ms=1 write_ms=0 worker_ms=11 slot=0 cold=false model_limit=200000 -> modify
```

Compare out_bytes to in_bytes. The wire_bytes, model_limit, the _ms timings, and slot fields are diagnostic, so ignore them here.

For ongoing measurement rather than per-request lines, tsheadroom exposes Prometheus metrics at http://tsheadroom.<tailnet-name>.ts.net/metrics, including headroom_tokens_saved_total.

Before you widen models to "**", run a representative coding-agent or RAG task through the scoped grant and confirm the responses are unaffected.

You have finished this step, and the whole setup, when the log shows -> modify with a reduced out_bytes for a tool-heavy request. If every request logs allow, work through [Troubleshooting][ar-troubleshooting]. To turn compression off, refer to [Roll back or disable compression][ar-rollback].

## Roll back or disable compression

Compression now runs on live traffic, so keep an off switch ready.

* To stop compression, remove the send_hooks entry from the grant, or remove the grant, and save. Traffic flows uncompressed immediately.

* To stop compression for one provider, narrow models back down.

* Because the hook is fail_open, even leaving tsheadroom stopped is non-blocking. Removing the grant is the clean way to disable it.

* To decommission the device, stop the container with docker compose down, then delete the tsheadroom device from the [Machines](https://console.tailscale.com/admin/machines) page.

## Troubleshooting

If the hook does not behave as expected, work down this section. The model-load case follows the table because it needs more explanation.
