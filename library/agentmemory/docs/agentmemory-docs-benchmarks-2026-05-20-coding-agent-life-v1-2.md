---
title: "2026-05-20 — coding-agent-life-v1 (v0.9.26): Notes"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-05-20-coding-agent-life-v1.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@007a1a7 (2026-10-06)"
task: "Use 2026-05-20 — coding-agent-life-v1 (v0.9.26): Notes."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-05-20-coding-agent-life-v1.md
---

# 2026-05-20 — coding-agent-life-v1 (v0.9.26)

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-05-20-coding-agent-life-v1.md · Verified against: agentmemory@007a1a7 (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use 2026-05-20 — coding-agent-life-v1 (v0.9.26): Notes.

## Notes

- The single-session-feature tie (Which PR introduced helm chart support?) is interesting: query says PR introduced helm chart and gold session has helm chart literally — grep wins on lexical exactness, hybrid matches but doesn't outperform.
- The corpus is intentionally small for fast iteration. Hardening targets: paraphrased queries, synonym substitution, in-corpus distractors with shared keywords, longer multi-session chains.
- Vector adapter not measured here — requires OPENAI_API_KEY; will be added in a follow-up scorecard alongside LongMemEval _s.
