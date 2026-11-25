---
title: "How CodeBurn reads your data: Reading the dashboard"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use How CodeBurn reads your data: Reading the dashboard."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works-4.md
---

# How CodeBurn reads your data

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/how-it-works.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use How CodeBurn reads your data: Reading the dashboard.

## Reading the dashboard

CodeBurn surfaces the data; you read the story. A few patterns worth knowing:

| Signal you see | What it might mean |
|---|---|
| Cache hit < 80% | System prompt or context is not stable, or caching is not enabled |
| Lots of Read calls per session | Agent re-reading same files, missing context |
| Low 1-shot rate (Coding 30%) | Agent struggling with edits, retry loops |
| Opus 4.8 dominating cost on small turns | Overpowered model for simple tasks |
| dispatch_agent / task heavy | Sub-agent fan-out, expected or excessive |
| No MCP usage shown | Either you don't use MCP servers, or your config is broken |
| Bash dominated by git status, ls | Agent exploring instead of executing |
| Conversation category dominant | Agent talking instead of doing |

These are starting points, not verdicts. A 60% cache hit on a single experimental session is fine. A persistent 60% cache hit across weeks of work is a config issue.
