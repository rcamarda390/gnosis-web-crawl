---
title: "Kimi Code: Subagent accounting (verified at source)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kimicode.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Kimi Code: Subagent accounting (verified at source)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kimicode.md
---

# Kimi Code

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kimicode.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Kimi Code: Subagent accounting (verified at source).

## Subagent accounting (verified at source)

Subagent token usage is recorded only in the subagent's own wire.jsonl.
When a subagent completes, the parent's wire receives a subagent.completed
summary event (informational, ignored by this parser), never a usage.record
mirroring the child's tokens (see MoonshotAI/kimi-code,
packages/agent-core/src/session/subagent-host.ts). Summing usage.record
events across all agent wires therefore does not double count.
