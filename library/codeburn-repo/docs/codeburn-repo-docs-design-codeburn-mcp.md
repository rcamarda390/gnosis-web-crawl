---
title: "CodeBurn MCP Server — Design Spec"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Design Spec."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-2.md
---

# CodeBurn MCP Server — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Design Spec.

- Date: 2026-06-02
- Status: Approved design (pre-implementation)
- Author: brainstormed + validator/devil's-advocate hardened

## 1. Context & Goal

CodeBurn already aggregates rich AI-coding usage/cost data (by task, model, project, provider; retry tax; routing waste; optimize findings; 365-day history). This spec adds an MCP server that exposes that data to AI agents (Claude Code, Cursor, Claude Desktop) so an agent can answer "where did my tokens go?" and "how do I spend less?" mid-conversation.

Why (and why not): This is a product / differentiation play, not a downloads play. We measured that MCP is a niche *download* lever (@ccusage/mcp ≈ 1.1% of ccusage's downloads; competitor tokscale ships no MCP), and the real download lever is npx-first CLI positioning — tracked separately. The MCP's value is agent-facing utility on data competitors don't expose (retry tax, routing waste, one-shot rate, task attribution).

## 2. Decisions (from brainstorming)

1. Use case: unified — serves both live self-optimization and historical analysis from one tool set.
2. Output contract: every tool returns a ready-to-display markdown table *and* the same data as structured JSON.
3. Architecture: Approach A — a codeburn mcp subcommand on the existing CLI (no second package), reusing the existing aggregation; run as a long-lived in-process stdio server.
4. Tool surface: 2 tools — get_usage and get_savings. (compare_periods cut — no reusable backend, overlap-incoherent.)
5. Privacy: project/session names hashed by default (project-<6hex>); real names only when include_project_names: true. Absolute paths never exposed.

## Process model

- codeburn mcp starts a resident, in-process MCP server over stdio (StdioServerTransport). Not exec-per-call — a resident process is required so the existing in-process session cache (180s TTL, src/parser.ts) amortizes across tool calls. Measured cost otherwise: --period all is ~17.6s even warm when the process exits between calls.
- First line of the mcp action: console.log = console.error. The aggregation path is stdout-clean today (writes go to stderr), but the global preAction hook and runOptimize contain stdout console.logs; reassigning immunizes the JSON-RPC stream against any present or future stdout write. (Verified: scanAndDetect, parseAllSessions, providers, caches, buildMenubarPayload do not write to stdout.)
- Pre-warm today usage on boot so the first interactive call is fast.

## Modules

- src/usage-aggregator.ts *(new)* — extracted from the inline logic in the status handler (src/main.ts ~476–760):
  - buildUsage(period, opts): Promise<MenubarPayload> — cheap path, no optimize pass.
  - buildSavings(period, opts): Promise<MenubarPayload> — adds scanAndDetect (optimize findings + retry tax + routing waste).
  - opts: { provider?: string; project?: string[]; exclude?: string[]; range?: ResolvedRange }. The provider and project/range filters are required for parity — the status body forks on isAllProviders and resolves a range from day/days/from/to before period. status --format menubar-json is refactored to call these (one shared path).
- src/mcp/server.ts *(new)* — builds McpServer, registers the 2 tools, connects StdioServerTransport, owns the in-flight coalescing map and the empty-state messages.
- src/mcp/tables.ts *(new)* — compact markdown renderers per slice, reusing format.ts and models-report.ts where they already render tables.
- src/mcp/redact.ts *(new)* — stable pseudonym hashing for project/session names; applied unless the caller passes include_project_names: true.
- src/main.ts — add .command('mcp') that dynamic-import()s ./mcp/server.js and starts it.
