---
title: "OpenCode + DeepSeek: What's NOT in this guide"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use OpenCode + DeepSeek: What's NOT in this guide."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-deepseek.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-deepseek-2.md
---

# OpenCode + DeepSeek

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use OpenCode + DeepSeek: What's NOT in this guide.

## What's NOT in this guide

- Claude or GPT models — this setup uses DeepSeek exclusively
- Deprecated model names — deepseek-chat and deepseek-reasoner are
  compatibility aliases slated for removal; use deepseek-v4-pro and
  deepseek-v4-flash instead
- Kompress (ML compression) — requires extra dependencies; SmartCrusher
  handles the majority of use cases
- Any code changes — headroom ships full DeepSeek support natively
  (model tables, pricing, tokenizers, domain detection)
