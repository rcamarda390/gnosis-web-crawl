---
title: "OpenCode: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/opencode.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use OpenCode: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-opencode.md
---

# OpenCode

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/opencode.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use OpenCode: Quirks.

## Quirks

- Schema validation is loud. When a required table is missing, the parser logs an actionable warning telling the user which table is gone and what version of OpenCode it expects. This is the right behavior; do not silently swallow these.
- Source paths are encoded as <dbPath>:<sessionId>.
- Discovery only emits root sessions (parent_id IS NULL) to avoid double
  counting. Parsing a root session walks the whole session.parent_id subtree,
  archived children included — OpenCode's archive is organizational, the rows
  stay — so child and grandchild agent sessions contribute their message,
  token, and tool usage back to the root session.
- Each message's parts are indexed; preserving the order matters for reasoning-token correctness.
- Tokens are reported across input, output, reasoning, cache.read, and cache.write. Anthropic semantics.
- A turn or session rollup whose model CodeBurn cannot price keeps OpenCode's
  recorded cost (as fallbackCostUSD on the cached call), unless the user
  declared the id free (model-flat-rate, a zero-rate price override, a local
  model). Tokens still win whenever the id prices, including after a catalog
  update or price override.
- Assistant messages with missing router usage are kept as zero-cost calls
  when their parts contain non-empty text or tool activity. Empty zero-usage
  assistant placeholders are still skipped.
- External MCP tools are stored as <server>_<tool> names (for example
  clickup_clickup_get_task). The provider normalizes those to CodeBurn's
  canonical mcp__<server>__<tool> names before aggregation so shared MCP
  panels and optimize findings count OpenCode usage.

## When fixing a bug here

1. The 558-line test suite catches a lot. Run npx vitest run tests/providers/opencode.test.ts before and after any change.
2. If the bug is "missing table" warning, do not catch and silence it. Either upgrade the version expectation in the parser or document the breaking schema change.
3. If the bug is "reasoning tokens off by one", check the parts index ordering.
