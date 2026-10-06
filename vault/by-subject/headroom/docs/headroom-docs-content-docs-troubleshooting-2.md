---
title: "Troubleshooting: Dashboard shows 0 compressed/saved tokens after upgrading to 0.31.0"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Troubleshooting: Dashboard shows 0 compressed/saved tokens after upgrading to 0.31.0."
relates_to: ["headroom-docs-content-docs-troubleshooting", "headroom-docs-content-docs-troubleshooting-3"]
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Troubleshooting: Dashboard shows 0 compressed/saved tokens after upgrading to 0.31.0.

## Dashboard shows 0 compressed/saved tokens after upgrading to 0.31.0

**Symptom**: After upgrading from 0.27.0 to 0.31.0, the dashboard's compression / "Tokens Saved" figures read ~0, even though total token spend is the same or **lower** than before.

**Cause**: This is a default-mode change, not a regression. 0.31.0 ships the `coding` savings profile as the out-of-box default, and `coding` runs the proxy in **cache** mode (see [Savings profiles](/docs/proxy#savings-profiles)). Cache mode freezes the provider prefix and compresses only the newest turn *delta* — this deliberately avoids busting the provider's prompt cache. So the **compression** figure is small, and the savings shift to **cheaper prefix-cache reads** (cached input tokens are billed at a fraction of list price). On a short prompt there is little delta to compress, so the compression tile can read ~0 while your actual cost still drops.

**Where the savings show up**: Look at the **Prefix Cache Impact** panel and the **Compression vs Cache** tile on the dashboard — these reflect cache-read savings rather than per-request compression. The headline "Tokens Saved" tile only counts compression, so in cache mode it understates the real benefit.

**To get 0.27.0-style compression numbers back**: run the proxy in token mode, which prioritizes visible compression. Use this to compare or diagnose, not as a permanent setting — `cache` is the default because prefix-cache stability is usually worth more on a real agent workload than a larger headline compression number:

```bash
# Per run
headroom proxy --mode token

# Or pick a token-mode profile
HEADROOM_SAVINGS_PROFILE=balanced headroom proxy   # ~70% target
HEADROOM_SAVINGS_PROFILE=agent-90 headroom proxy   # ~90% target
```

Trade-off: token mode maximizes visible compression but rewrites prior turns, which can reduce provider prefix-cache hits — so raw compression goes up while cache-read savings go down. Cache mode is the default because, for long coding sessions, preserving the prefix cache usually wins overall.

## Claude Code context window is larger through the proxy

**Symptom**: After pointing Claude Code at Headroom (`ANTHROPIC_BASE_URL`), `/context all`
shows **more** tokens used than a direct session — the "System tools" and "MCP tools"
lines grow by tens of thousands of tokens, before you send any message.

**Cause**: Claude Code normally defers most tool schemas behind its server-side
**Tool Search Tool** (it sends only tool *names* and loads full schemas on demand).
It enables this only when it believes it is talking directly to `api.anthropic.com`.
The moment `ANTHROPIC_BASE_URL` is a custom host, Claude Code can't assume the endpoint
supports the feature, so it falls back to **eagerly** materializing every tool schema
into the local context window. This is a Claude Code client-side decision made before
the request reaches the proxy — no proxy header can reverse it.

**Solution**: set `ENABLE_TOOL_SEARCH` so Claude Code keeps deferring tools through the
proxy. The proxy forwards the `tool_reference` blocks correctly, so deferral works
end-to-end (both streaming and non-streaming, subscription and API-key auth).

```bash
# Easiest: `headroom wrap claude` sets ENABLE_TOOL_SEARCH=true automatically.
headroom wrap claude

# Choose the mode (true = always defer, the default; auto / auto:N = defer only
# when tool definitions exceed N% of the budget; false = off):
headroom wrap claude --tool-search auto

# Running `claude` manually instead of via wrap? Set it yourself:
ENABLE_TOOL_SEARCH=true ANTHROPIC_BASE_URL=http://localhost:8787 claude
```

**Verify (before / after)** with `/context all` in a fresh session, no messages sent:

| Section | Eager (no `ENABLE_TOOL_SEARCH`) | Deferred (`ENABLE_TOOL_SEARCH=true`) |
| --- | --- | --- |
| System tools | fully materialized | deferred subset |
| MCP tools | every tool shows a token cost | `(loaded on-demand)`, 0 tokens |

When deferral is off, the proxy log also prints a one-time hint naming the fix.
