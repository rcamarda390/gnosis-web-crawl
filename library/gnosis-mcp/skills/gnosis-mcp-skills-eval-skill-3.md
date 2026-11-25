---
title: "Eval: When to skip /gnosis:eval"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/eval/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Eval: When to skip /gnosis:eval."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-eval-skill.md
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-eval-skill-2.md
---

# Eval

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/eval/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Eval: When to skip /gnosis:eval.

## When to skip /gnosis:eval

- Any question about the user's actual corpus → gnosis-mcp eval cannot
  answer it; go to Step 1b.
- BEIR-style public benchmark → use tests/bench/bench_beir.py instead. That's external validity; eval is in-distribution validity.
- End-to-end MCP round-trip timing → tests/bench/bench_mcp_e2e.py.
- Comparison across embedders → scripts/bench-embedders.sh for the full matrix.

## What the numbers mean for non-experts

See [docs/how-we-measure-search.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-how-we-measure-search.md)
for a plain-English explainer of Hit@K / MRR / nDCG (if that doc
exists in this corpus; otherwise point at the gnosismcp.com version:
https://gnosismcp.com/docs/how-we-measure-search).
