---
title: "CodeBurn MCP Server — Design Spec: Dependencies & build"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Design Spec: Dependencies & build."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-3.md
---

# CodeBurn MCP Server — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Design Spec: Dependencies & build.

## Dependencies & build

- Add to dependencies: @modelcontextprotocol/sdk@^1.29.0 (v1 line; import paths @modelcontextprotocol/sdk/server/mcp.js and /server/stdio.js) and zod@^3.25 (NOT transitive — it's a peer dep of the SDK and absent from the lockfile today).
- Add to tsup.config.ts: external: ['@modelcontextprotocol/sdk', 'zod']. The current config bundles all deps (splitting: false, no external), so without this a dynamic import would inline the SDK (~MBs) into dist/main.js. Externalizing keeps dist small and makes the dynamic import a real lazy load from node_modules. (files: ["dist"] means externalized deps must be runtime dependencies.)
- Pin the SDK major: a separately-named v2 package exists with different import paths; ^1.29.0 keeps the v1 paths valid.

## 4. Tool Surface

Period enum (LLM-clear names, mapped internally): today→today, last_7_days→week, last_30_days→30days, month_to_date→month, last_6_months→all. Documented: last_6_months is the maximum window (codeburn's "all" = ~6 months); history is summarized, not dumped.

Both tools carry annotations { readOnlyHint: true, openWorldHint: false, idempotentHint: true, title }, a zod inputSchema and outputSchema, and return { content: [{ type:'text', text: <markdown table> }], structuredContent: <object matching outputSchema> }.

## 4.1 get_usage

- title: "CodeBurn — usage & cost"
- description (agent-facing): "Show AI coding token spend and usage for a period. Omit by for a headline summary; set by to break it down by project, model, task, or provider. Fast (does not run the deeper savings analysis). Data is local to this machine and current as of the last scan."
- inputSchema:
  - period?: enum (default today)
  - by?: "project" | "model" | "task" | "provider"
  - limit?: number (default 20, max 100) — row cap for breakdowns
  - include_project_names?: boolean (default false)
- Behavior: no by → headline (cost, calls, sessions, input/output tokens, cache-hit %, one-shot rate) + top-N models/projects/tasks. With by → one ranked table for that dimension (project→topProjects, model→topModels, task→topActivities, provider→providers cost map). Uses buildUsage (cheap path).
- outputSchema: the relevant subset of MenubarPayload.current (typed).

## 4.2 get_savings

- title: "CodeBurn — savings opportunities"
- description (agent-facing): "Find ways to reduce AI coding cost for a period: optimization findings, retry tax (money spent re-doing work), and routing waste (what you'd have saved on a cheaper model). Runs a deeper analysis, so it is slower than get_usage."
- inputSchema: period?: enum (default last_7_days — never default to the slow last_6_months), include_project_names?: boolean (default false).
- Behavior: runs buildSavings; returns optimize findings (title, impact, $ saved), retry tax (total + by model), routing waste (total savings, baseline model, by model).
- outputSchema: { optimize, retryTax, routingWaste } (typed).

## 4.3 Server instructions

> "CodeBurn exposes local AI-coding spend data. Use get_usage for spend/usage and breakdowns (fast); use get_savings to find cost reductions (slower). Project names are pseudonymized unless you pass include_project_names: true. All data is read locally from this machine; last_6_months is the widest window. Numbers reflect the most recent scan and may lag the current in-flight session by a short interval."

## 5. Data Flow

```
agent tool call
  → zod inputSchema validation        (invalid params → protocol error, auto)
  → in-flight coalesce on {kind, period, opts-hash}  (parallel callers share one scan)
  → buildUsage / buildSavings(period, {provider:'all', ...})
        → parseAllSessions with PER-PROVIDER allSettled isolation → degraded[]
        → existing 180s in-process session cache amortizes
  → redact project/session names unless include_project_names
  → render markdown table + build structuredContent (validated vs outputSchema)
  → return { content:[{type:'text',text}], structuredContent }   (isError:true on failure)
```
