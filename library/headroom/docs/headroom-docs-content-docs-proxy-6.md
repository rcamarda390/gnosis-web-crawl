---
title: "Proxy Server: Built-in profiles"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Built-in profiles."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-5.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-7.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Built-in profiles.

## Built-in profiles

| Profile | Target savings | proxy_mode | force_kompress | Best for |
|---------|---------------|------------|---------------|----------|
| coding (default) | ~50% of new input tokens (emergent) | cache | No | Coding agents — preserves Anthropic prefix-cache stability. Whole-request and lifetime ratios are much lower in cache mode. |
| agent-90 | ~90% of new input tokens | token | Yes | Non-coding, cost-sensitive, or high-volume workloads |
| balanced | ~70% of new input tokens | token | No | General-purpose moderate compression |
| general | ~60% of new input tokens (emergent) | token | No | Non-coding chat, little code in context |

coding (default) — Optimizes for coding-agent workloads with Anthropic. Uses cache mode (proxy_mode="cache"): compresses only the newest delta in each turn so the provider's prefix-cache is never busted. User messages are compressed, system prompts preserved (hottest cache). protect_recent is 0 — in cache mode the delta already *is* the newest turn, so a turn-count guard would suppress the only thing cache mode compresses; byte-exact fidelity instead comes from protect_reads=True (file reads are never lossy-compressed). Lossless-first with lossy fallback; tool search and cross-turn dedup enabled. This is the profile that headroom wrap uses.

agent-90 — Forces ML-based (Kompress) compression with a 10% keep-ratio, ignoring the lossless path. Compresses both user and system messages. Designed for non-coding or cost-sensitive workloads where maximum compression is the goal.

balanced — Token-mode compression with a 30% keep-ratio. Uses the standard lossless pipeline (does not force Kompress). Protects 4 recent turns. A safe general-purpose profile.

general — Token-mode compression for non-coding conversations. No turn protection (protect_recent=0 — nothing code-positional to preserve) and does not compress user or system messages. Uses the standard lossless pipeline.

## Profile defaults and overrides

Profiles seed compression settings. For a direct headroom proxy invocation, explicit mode settings take precedence in this order: --mode (CLI) > HEADROOM_MODE (environment) > the cache default. The selected profile does not replace that final fallback, but wrapped launches may pre-seed HEADROOM_MODE. The coding profile defaults to cache, and an explicit --mode token still takes effect:

```bash
# Coding's default mode is cache
headroom proxy
# An explicit CLI mode overrides the profile default
headroom proxy --mode token
# An explicit environment mode also overrides the profile default
HEADROOM_MODE=token HEADROOM_SAVINGS_PROFILE=coding headroom proxy
```

You can also choose a profile whose default is token mode:

```bash
HEADROOM_SAVINGS_PROFILE=agent-90 headroom proxy --mode token
```

## Extending a profile with env overrides

Profile defaults are applied only when the corresponding env var is not already set. You can start from a named profile and override individual settings:

```bash
# Start from coding but force Kompress on
HEADROOM_SAVINGS_PROFILE=coding HEADROOM_FORCE_KOMPRESS=1 headroom proxy

# Start from balanced but lower the keep-ratio
HEADROOM_SAVINGS_PROFILE=balanced HEADROOM_TARGET_RATIO=0.15 headroom proxy
```

## Custom profiles

For permanent custom profiles, see the profile definitions in headroom/agent_savings.py. Each profile is an AgentSavingsProfile dataclass with fields for compression mode, target ratio, turn protection, and pipeline toggles.
