---
title: "CodeBurn MCP Server — Implementation Plan: Task 2: Move buildPeriodData into a shared module"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan: Task 2: Move buildPeriodData into a shared module."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-3.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan: Task 2: Move buildPeriodData into a shared module.

## Task 2: Move buildPeriodData into a shared module

buildPeriodData is currently a private function in main.ts:410. The aggregator needs it, so move it to the new module and import it back into main.ts.

Files:
- Create: src/usage-aggregator.ts
- Modify: src/main.ts:410 (remove local def), import section

- [ ] Step 1: Create the module with buildPeriodData moved verbatim

Create src/usage-aggregator.ts. Move the entire function buildPeriodData(label: string, projects: ProjectSummary[]): PeriodData { ... } body from main.ts into it, exported, with imports it needs:

```ts
import type { ProjectSummary } from './types.js'
import { type PeriodData } from './menubar-json.js'

export function buildPeriodData(label: string, projects: ProjectSummary[]): PeriodData {
  // ... exact body moved from main.ts:410 ...
}
```

(Copy the body unchanged. Add any imports the body references — e.g. getShortModelName from ./models.js — until npx tsc --noEmit is clean.)

- [ ] Step 2: Update main.ts to import it and delete the local copy

Remove the function buildPeriodData(...) {...} at main.ts:410. Add to the import block near the top:

```ts
import { buildPeriodData } from './usage-aggregator.js'
```

- [ ] Step 3: Typecheck + run the full suite (parity guard)

Run: npx tsc --noEmit && npm test
Expected: typecheck clean; all existing tests pass (the status paths still use buildPeriodData, now imported).

- [ ] Step 4: Commit

```bash
git add src/usage-aggregator.ts src/main.ts
git commit -m "refactor: move buildPeriodData into usage-aggregator module"
```

## Task 3: Extract buildMenubarPayloadForRange

Move the status menubar-json aggregation block (main.ts:485–759, everything after periodInfo/now are computed, ending at the console.log) into the aggregator as a function that returns the payload instead of printing it.

Files:
- Modify: src/usage-aggregator.ts (add the function)
- Modify: src/main.ts:476–761 (call it)
- Test: existing tests/cli-status-menubar.test.ts is the parity guard

- [ ] Step 1: Add the function signature + types to src/usage-aggregator.ts

## Task 3: Extract buildMenubarPayloadForRange (cont. 1)

```ts
import { homedir } from 'node:os'
import type { ProjectSummary, DateRange } from './types.js'
import { type PeriodData, type ProviderCost, type BreakdownArrays, type MenubarPayload, buildMenubarPayload } from './menubar-json.js'
import { parseAllSessions, getAllProviders, filterProjectsByName, filterProjectsByDays } from './parser.js'
import { aggregateProjectsIntoDays, buildPeriodDataFromDays } from './day-aggregator.js'
import { aggregateModelEfficiency } from './model-efficiency.js'
import { scanAndDetect } from './optimize.js'
import { hydrateCache, loadDailyCache, getDaysInRange, toDateString, BACKFILL_DAYS, type DailyCache } from './daily-cache.js'

export type PeriodInfo = { range: DateRange; label: string }
export type AggregateOpts = {
  provider?: string
  project?: string[]
  exclude?: string[]
  daysSelection?: { range: DateRange; label: string; days: Set<string> } | null
  optimize?: boolean
}

export async function buildMenubarPayloadForRange(
  periodInfo: PeriodInfo,
  opts: AggregateOpts = {},
): Promise<MenubarPayload> {
  const pf = opts.provider ?? 'all'
  const daysSelection = opts.daysSelection ?? null
  const fp = (p: ProjectSummary[]) => filterProjectsByName(p, opts.project ?? [], opts.exclude ?? [])
  // ... moved block from main.ts:485–757 (now/todayStart/... through breakdowns) ...
  const optimize = opts.optimize === false ? null : await scanAndDetect(scanProjects, scanRange)
  return buildMenubarPayload(currentData, providers, optimize, dailyHistory, retryTax, routingWaste, breakdowns)
}
```

Move lines main.ts:485–757 (from const now = new Date() through the breakdowns IIFE) into the body unchanged. The block already references only the symbols imported above plus homedir(). hydrateCache is imported from ./daily-cache.js (same module as loadDailyCache); if tsc reports a different source, follow the import it suggests.

- [ ] Step 2: Precondition note — pricing
