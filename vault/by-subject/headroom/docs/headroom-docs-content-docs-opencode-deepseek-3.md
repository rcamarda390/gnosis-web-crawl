---
title: "OpenCode + DeepSeek: Output shaping shows no savings"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use OpenCode + DeepSeek: Output shaping shows no savings."
relates_to: ["headroom-docs-content-docs-opencode-deepseek", "headroom-docs-content-docs-opencode-deepseek-2"]
---

# OpenCode + DeepSeek

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use OpenCode + DeepSeek: Output shaping shows no savings.

## Output shaping shows no savings

Output savings are measured against a learned baseline (it compares "what the
model actually emitted" vs "what it would have emitted unshaped"). After a few
sessions, run:

```bash
headroom learn --verbosity --apply
```

This builds the baseline, and `/stats` will show output savings numbers. The
shaper is active immediately — the numbers just need calibration.

---

## What's NOT in this guide

- **Claude or GPT models** — this setup uses DeepSeek exclusively
- **Deprecated model names** — `deepseek-chat` and `deepseek-reasoner` are
  compatibility aliases slated for removal; use `deepseek-v4-pro` and
  `deepseek-v4-flash` instead
- **Kompress (ML compression)** — requires extra dependencies; SmartCrusher
  handles the majority of use cases
- **Any code changes** — headroom ships full DeepSeek support natively
  (model tables, pricing, tokenizers, domain detection)
