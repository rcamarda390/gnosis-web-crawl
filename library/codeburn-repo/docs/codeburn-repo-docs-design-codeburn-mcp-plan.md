---
title: "CodeBurn MCP Server — Implementation Plan"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-2.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan.

> For agentic workers: REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

Goal: Add a codeburn mcp stdio MCP server exposing CodeBurn's usage/cost data to AI agents via two tools (get_usage, get_savings), each returning a markdown table plus typed structured JSON.

Architecture: Extract the existing status --format menubar-json aggregation into one reusable buildMenubarPayloadForRange(periodInfo, opts) (with an optimize boolean — the only expensive call, scanAndDetect, is skipped for get_usage). A long-lived in-process McpServer registers the two tools, injects the aggregator for testability, coalesces concurrent calls, hashes project names by default, and relies on the existing 180 s parser cache for warm reuse.

Tech Stack: TypeScript (ESM, type: module, node ≥ 22.13), commander, @modelcontextprotocol/sdk@^1.29 (v1), zod, tsup, vitest.

## File Structure

- Create src/usage-aggregator.ts — owns buildPeriodData (moved from main.ts) and the extracted buildMenubarPayloadForRange(periodInfo, opts): Promise<MenubarPayload>. Single responsibility: turn a resolved date range + filters into a MenubarPayload.
- Create src/mcp/redact.ts — pseudonym() + redactProjectNames(payload, include). Privacy only.
- Create src/mcp/tables.ts — markdown renderers (renderSummaryTable, renderBreakdownTable, renderSavingsTable). Presentation only.
- Create src/mcp/server.ts — createServer(deps) (tool registration + handlers, aggregator injectable) and startStdioServer(version) (loadPricing + pre-warm + stdio transport).
- Modify src/main.ts — import buildPeriodData/buildMenubarPayloadForRange from the aggregator; refactor the status menubar branch to call the aggregator; add .command('mcp').
- Modify package.json — add @modelcontextprotocol/sdk + zod deps.
- Modify tsup.config.ts — external: ['@modelcontextprotocol/sdk', 'zod'].
- Create tests — tests/usage-aggregator.test.ts, tests/mcp-redact.test.ts, tests/mcp-tables.test.ts, tests/mcp-server.test.ts.

Internal MCP period names map to CodeBurn's: today→today, last_7_days→week, last_30_days→30days, month_to_date→month, last_6_months→all (≈6 months).

## Task 1: Add dependencies and externalize them in the bundle

Files:
- Modify: package.json (dependencies)
- Modify: tsup.config.ts

- [ ] Step 1: Add runtime deps

Run: npm install @modelcontextprotocol/sdk@^1.29.0 zod@^3.25.0 --save-exact=false
Expected: both appear under "dependencies" in package.json; node_modules/@modelcontextprotocol/sdk and node_modules/zod exist.

- [ ] Step 2: Externalize them so they are not inlined into dist/main.js

Edit tsup.config.ts to:

```ts
import { defineConfig } from 'tsup'

export default defineConfig({
  entry: ['src/main.ts'],
  format: ['esm'],
  target: 'node20',
  outDir: 'dist',
  clean: true,
  splitting: false,
  sourcemap: true,
  dts: false,
  external: ['@modelcontextprotocol/sdk', 'zod'],
})
```

- [ ] Step 3: Build and confirm the SDK is external (not bundled)

Run: npm run build && node -e "const s=require('fs').readFileSync('dist/main.js','utf8'); if(/from'@modelcontextprotocol\/sdk|require\(.@modelcontextprotocol\/sdk./.test(s.replace(/\s/g,''))||!/McpServer/.test(s)){} console.log('built, bytes', s.length)"
Expected: build succeeds, prints built, bytes <n>. (The SDK isn't imported anywhere yet, so this just verifies the config builds.)

- [ ] Step 4: Commit

```bash
git add package.json package-lock.json tsup.config.ts
git commit -m "build(mcp): add @modelcontextprotocol/sdk + zod, externalize in tsup"
```
