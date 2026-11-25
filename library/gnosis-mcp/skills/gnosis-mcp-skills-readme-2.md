---
title: "Skills for gnosis-mcp: v0.11 reminders"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Skills for gnosis-mcp: v0.11 reminders."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-readme.md
---

# Skills for gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Skills for gnosis-mcp: v0.11 reminders.

## v0.11 reminders

- Chunk size defaults to 2000 chars — based on the Feb 2026 sweep
  on a real dev-docs corpus. Tune per-corpus with /gnosis:tune.
- Cross-encoder reranker is off by default and the docs actively
  warn against enabling on developer documentation — it drops nDCG by
  ~27 points on our corpus. Opt in only after /gnosis:tune full
  confirms it helps *yours*.
- Hybrid search is available but on vocabulary-matched corpora
  (typical dev docs), it produces the same top-10 as keyword. Not a
  bug; hybrid shines on paraphrase-heavy domains. Leave it off if
  your tune results show no lift.
