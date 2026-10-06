---
title: "Configuration: Cold-prefix hook & reasoning compaction"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Configuration: Cold-prefix hook & reasoning compaction."
relates_to: ["headroom-docs-content-docs-configuration", "headroom-docs-content-docs-configuration-7", "headroom-docs-content-docs-configuration-9"]
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Configuration: Cold-prefix hook & reasoning compaction.

## Cold-prefix hook & reasoning compaction

Two related optimizations target tokens that agent harnesses re-send every turn:
model **reasoning** (re-billed as input on Kimi/GLM/DeepSeek and on Claude 4.6+),
and the **prefix** itself once its prompt cache has lapsed. All flags below are
**off by default** — the base proxy is unchanged until you opt in.

**What to set for what:**

| Goal | Set | Notes |
|------|-----|-------|
| Shrink Kimi/GLM/DeepSeek reasoning re-sent each turn | `HEADROOM_THINKING_COMPACT=1` (+ `HEADROOM_KOMPRESS_ENDPOINT` for the best ratio) | Warm turns Kompress the reasoning; cold turns drop it. No-op for Claude/Codex/OpenAI (their reasoning is an encrypted handle, already cheap on resend). |
| Recompact a dead-cache prefix instead of re-sending it whole | `HEADROOM_COLD_RECOMPACT=1` (+ `HEADROOM_DEDUPE=1`) | Fires only when the cache has genuinely lapsed. Works in both `cache` and `token` mode. |
| Learn each provider's real cache TTL | `HEADROOM_CACHE_TTL_LEARN=1`, then run the `headroom-cache-ttl` estimator periodically | Sharpens cold detection for providers that don't expose a TTL (Kimi/OpenAI). |

**How cold detection knows the TTL.** A wrong "cold" call would recompact a
*warm* prefix and bust the cache, so the TTL must be right:

- **Claude Code:** read exactly, from the request's `cache_control.ttl` plus CC's
  own controls — `ENABLE_PROMPT_CACHING_1H` (1h), `FORCE_PROMPT_CACHING_5M` (5m),
  and `DISABLE_PROMPT_CACHING` (+ per-model `DISABLE_PROMPT_CACHING_<FAMILY>`),
  which turns caching off and makes every turn a free recompaction candidate.
- **Kimi / OpenAI / Codex:** they don't expose a TTL, so detection uses a
  conservative default until the learner (`HEADROOM_CACHE_TTL_LEARN` + the
  `headroom-cache-ttl` plugin) fills in the real value from observed hits/misses.

**Running the estimator.** With `HEADROOM_CACHE_TTL_LEARN=1` set on the proxy,
run the batch estimator periodically (cron / launchd — it is deliberately
out-of-process so it can never touch the request path):

## Cold-prefix hook & reasoning compaction (cont. 1)

```bash
headroom-cache-ttl            # reads cache_ttl_observations.jsonl, writes cache_ttl_learned.json
headroom-cache-ttl --dry-run  # print the estimate table without writing
```

It emits a TTL for a `provider/model` only when the observations bound it on
both sides — hits at some idle prove the cache was still alive (lower bound),
`ttl_expiry` misses at a larger idle prove it was dead (upper bound) — and it
writes the upper end of that interval: overestimating a TTL only skips a
recompaction, while underestimating one would bust a warm cache. Estimates are
never pooled across models: one model's expiry says nothing about another's
TTL, so a cross-model aggregate could close one model's interval with another's
death evidence. Keys without death-evidence beyond their last observed hit are
skipped, as is any model with no estimate of its own; both keep the
conservative static default. The proxy picks up a rewritten table by mtime; no
restart needed.

**Can these be on by default?**

- `HEADROOM_THINKING_COMPACT` — **stays opt-in.** It rewrites model inputs
  (reasoning the model actively uses) and depends on Kompress, so its quality /
  latency trade should be a deliberate choice.
- `HEADROOM_COLD_RECOMPACT` — **opt-in today; a candidate to default for Claude
  Code** once TTL detection is field-validated. It only fires on confirmed-cold
  turns and recompacts losslessly, but a mis-read TTL would bust a warm cache
  (expensive), so it waits for confidence. For Kimi/OpenAI it should stay opt-in
  until the learner has data.
- `HEADROOM_CACHE_TTL_LEARN` — **the safest to default on:** observation-only, a
  size-bounded local log, and it respects `HEADROOM_STATELESS`. Kept opt-in for
  now so nothing is written to disk unasked.
