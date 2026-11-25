---
title: "CodeBurn MCP Server — Implementation Plan: Self-Review"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan: Self-Review."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-9.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan: Self-Review.

## Self-Review

- Spec coverage: in-process stdio server (Task 6/7) ✓; cheap vs optimize split via optimize flag (Task 3, refined — scanAndDetect is the only expensive call) ✓; 2 tools with annotations + outputSchema + isError (Task 6) ✓; hash-by-default redaction (Task 4) ✓; in-flight coalescing + pre-warm (Task 6) ✓; tsup external + pinned deps (Task 1) ✓; stdout guard (Task 7) ✓; period-enum rename + last_6_months semantics (Task 6 + instructions) ✓; empty-state message (Task 6) ✓; token discipline via limit + summarized history (Task 6, no daily array returned) ✓. Deviation: per-provider degraded[] deferred (documented above).
- Placeholders: none — every code step has full source; the only "move verbatim" steps (Tasks 2–3) are mechanical relocations of existing, cited code, gated by the existing parity test.
- Type consistency: buildMenubarPayloadForRange(PeriodInfo, AggregateOpts), redactProjectNames(MenubarPayload, boolean), renderBreakdownTable(payload, BreakdownBy, limit), createServer({version, aggregate}) — names/signatures consistent across tasks and tests.
