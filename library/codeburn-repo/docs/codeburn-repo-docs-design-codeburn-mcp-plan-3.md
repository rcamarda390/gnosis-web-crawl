---
title: "CodeBurn MCP Server — Implementation Plan: Task 3: Extract buildMenubarPayloadForRange (cont. 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan: Task 3: Extract buildMenubarPayloadForRange (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-4.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan: Task 3: Extract buildMenubarPayloadForRange (cont. 2).

## Task 3: Extract buildMenubarPayloadForRange (cont. 2)

The block assumes loadPricing() already ran. The status action calls it at main.ts:473; the MCP server will call it at startup (Task 6). Do not call loadPricing() inside the function.

- [ ] Step 3: Refactor the status menubar branch to call it

Replace main.ts:485–760 (the inline block + console.log + return) with:

```ts
const payload = await buildMenubarPayloadForRange(periodInfo, {
  provider: pf,
  project: opts.project,
  exclude: opts.exclude,
  daysSelection,
  optimize: opts.optimize !== false,
})
console.log(JSON.stringify(payload))
return
```

Keep main.ts:477–484 (the daysSelection/customRange/daySelection/periodInfo resolution) — periodInfo and daysSelection are the inputs now passed in. Add buildMenubarPayloadForRange to the existing import from ./usage-aggregator.js.

- [ ] Step 4: Typecheck + parity test

Run: npx tsc --noEmit && npx vitest run cli-status-menubar
Expected: clean typecheck; tests/cli-status-menubar.test.ts passes — i.e. status --format menubar-json output is unchanged (parity).

- [ ] Step 5: Add a direct unit test for the aggregator

Create tests/usage-aggregator.test.ts:

```ts
import { describe, expect, it } from 'vitest'
import { buildMenubarPayloadForRange } from '../src/usage-aggregator.js'
import { getDateRange } from '../src/cli-date.js'

describe('buildMenubarPayloadForRange', () => {
  it('returns a zero payload with no data and skips optimize when optimize:false', async () => {
    const payload = await buildMenubarPayloadForRange(getDateRange('today'), { provider: 'all', optimize: false })
    expect(payload.current.cost).toBe(0)
    expect(payload.current.calls).toBe(0)
    expect(payload.optimize.findingCount).toBe(0)
    expect(Array.isArray(payload.current.topProjects)).toBe(true)
  })
})
```

Run: npx vitest run usage-aggregator
Expected: PASS (uses the empty real environment; scanAndDetect not called because optimize:false).

- [ ] Step 6: Commit

## Task 3: Extract buildMenubarPayloadForRange (cont. 3)

```bash
git add src/usage-aggregator.ts src/main.ts tests/usage-aggregator.test.ts
git commit -m "refactor: extract buildMenubarPayloadForRange for reuse by MCP"
```
