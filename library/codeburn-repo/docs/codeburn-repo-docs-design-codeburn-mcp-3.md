---
title: "CodeBurn MCP Server — Design Spec: 6. Privacy / Redaction"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Design Spec: 6. Privacy / Redaction."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-2.md
---

# CodeBurn MCP Server — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Design Spec: 6. Privacy / Redaction.

## 6. Privacy / Redaction

- Name-bearing fields — topProjects[].name, topSessions[].project, topProjects[].sessionDetails — are replaced with stable pseudonyms project-<6hex(sha256(name))> unless include_project_names: true.
- Absolute paths are never emitted (they aren't in the payload today; the MCP must not enrich with them).
- Rationale: an MCP is an egress surface to possibly-remote/cloud agents; codeburn's brand is "data never leaves your machine." Hashing keeps breakdowns coherent (stable pseudonyms) without leaking identity; local users who want real names opt in per call.

## 7. Performance

- Two paths: get_usage uses the cheap aggregation (--no-optimize seam already exists; ~3s today, ~5s all). get_savings runs the optimize pass (~+13s) — isolated to the one tool that needs it. Without this split, every tool paid the 13s tax.
- Resident process + existing 180s session cache → warm calls are cheap.
- In-flight coalescing: concurrent calls for the same {kind, period, opts} await a single scan (agents fire tools in parallel).
- Pre-warm today usage on boot.
- Token discipline: breakdowns capped at limit (default 20); history is summarized (totals + top-N), never the full 365-day array; tables are compact.

## 8. Error Handling

- Invalid params → zod → MCP protocol error (auto).
- No data for period (fresh install) → isError: false with a friendly "no usage recorded for <period> yet — run some coding sessions" message (not a zero-filled table).
- One provider fails to parse → isolate via allSettled, return partial data, list skipped providers in degraded[] and a table footer note.
- Aggregation throw / payload-shape mismatch → isError: true with a clear message (incl. version-skew hint); never hang the transport.

## 9. Testing

- Parity: buildUsage('today', {provider:'all'}) deep-equals current status --format menubar-json --period today (plus one more period). Guards the extraction.
- Per-tool: fixture payload → expected markdown table (snapshot) + structuredContent keys; by each dimension; redaction on/off (no real names/paths leak when off; pseudonyms stable); empty-state message.
- MCP protocol smoke: in-memory transport — listTools returns the 2 tools with annotations + outputSchema; call each; assert result shape (content + structuredContent) and isError paths; concurrent identical calls coalesce to one scan.
- Build: assert SDK + zod are externalized (absent from dist) and declared in dependencies.

## 10. Out of Scope (v1 — YAGNI)

- HTTP/SSE transport (stdio only).
- compare_periods (agent can diff two get_usage calls; backend is net-new and overlap-incoherent).
- Write/mutating tools, auth, multi-machine/remote data.
- MCP prompts and resources primitives (tools-only v1; revisit if a "cost-review" prompt template proves useful).
- README "MCP" section and MCP-registry listings (lobehub/Smithery/mcp.so) — follow-up tasks, not code.

## 11. Provenance — review findings incorporated

Hardened by a validator + devil's-advocate pass:
- BLOCKER in-process resident server (caches don't help exec-per-call) — §3, §7.
- BLOCKER split cheap vs optimize path (optimize ≈ 70% of cost) — §7.
- BLOCKER redact names by default (raw repo names + dated spend would egress) — §6.
- MAJOR buildUsage/buildSavings signature carries provider/project/range for parity — §3.
- MAJOR tsup external + deps in dependencies; pin SDK ^1.29.0; add zod explicitly — §3.
- MAJOR per-provider allSettled isolation + degraded[] — §5, §8.
- MAJOR in-flight coalescing — §5, §7.
- MAJOR drop compare_periods; rename period enums; default today — §4, §10.
- MINOR console.log→console.error stdout guard; friendly empty-state; run compiled dist not tsx; validate payload shape; last_6_months is the real max — §3, §8, §4.
