---
title: "CodeBurn MCP Server — Implementation Plan: Task 4: Project-name redaction"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan: Task 4: Project-name redaction."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-5.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan: Task 4: Project-name redaction.

## Task 4: Project-name redaction

Files:
- Create: src/mcp/redact.ts
- Test: tests/mcp-redact.test.ts

- [ ] Step 1: Write the failing test

Create tests/mcp-redact.test.ts:

```ts
import { describe, expect, it } from 'vitest'
import { pseudonym, redactProjectNames } from '../src/mcp/redact.js'
import type { MenubarPayload } from '../src/menubar-json.js'

function payload(): MenubarPayload {
  const base = {
    name: 'secret-client-repo', cost: 5, sessions: 2, avgCostPerSession: 2.5, sessionDetails: [],
  }
  return {
    generated: '', optimize: { findingCount: 0, savingsUSD: 0, topFindings: [] }, history: { daily: [] },
    current: {
      label: 'Today', cost: 5, calls: 10, sessions: 2, oneShotRate: null, inputTokens: 0, outputTokens: 0,
      cacheHitPercent: 0, topActivities: [], topModels: [], providers: {},
      topProjects: [base], modelEfficiency: [],
      topSessions: [{ project: 'secret-client-repo', cost: 5, calls: 10, date: '2026-06-01' }],
      retryTax: { totalUSD: 0, retries: 0, editTurns: 0, byModel: [] },
      routingWaste: { totalSavingsUSD: 0, baselineModel: '', baselineCostPerEdit: 0, byModel: [] },
      tools: [], skills: [], subagents: [], mcpServers: [],
    },
  } as MenubarPayload
}

describe('redact', () => {
  it('pseudonym is stable and path-free', () => {
    expect(pseudonym('a')).toBe(pseudonym('a'))
    expect(pseudonym('secret-client-repo')).toMatch(/^project-[0-9a-f]{6}$/)
  })
  it('hashes project names by default, preserves numbers', () => {
    const out = redactProjectNames(payload(), false)
    expect(out.current.topProjects[0]!.name).toMatch(/^project-[0-9a-f]{6}$/)
    expect(out.current.topSessions[0]!.project).toMatch(/^project-[0-9a-f]{6}$/)
    expect(out.current.topProjects[0]!.cost).toBe(5)
  })
  it('keeps real names when include=true', () => {
    const out = redactProjectNames(payload(), true)
    expect(out.current.topProjects[0]!.name).toBe('secret-client-repo')
  })
})
```

- [ ] Step 2: Run to verify failure

## Task 4: Project-name redaction (cont. 1)

Run: npx vitest run mcp-redact
Expected: FAIL ("Cannot find module '../src/mcp/redact.js'").

- [ ] Step 3: Implement

Create src/mcp/redact.ts:

```ts
import { createHash } from 'node:crypto'
import type { MenubarPayload } from '../menubar-json.js'

export function pseudonym(name: string): string {
  return `project-${createHash('sha256').update(name).digest('hex').slice(0, 6)}`
}

export function redactProjectNames(payload: MenubarPayload, includeNames: boolean): MenubarPayload {
  if (includeNames) return payload
  return {
    ...payload,
    current: {
      ...payload.current,
      topProjects: payload.current.topProjects.map(p => ({ ...p, name: pseudonym(p.name) })),
      topSessions: payload.current.topSessions.map(s => ({ ...s, project: pseudonym(s.project) })),
    },
  }
}
```

- [ ] Step 4: Run to verify pass

Run: npx vitest run mcp-redact
Expected: PASS (3 tests).

- [ ] Step 5: Commit

```bash
git add src/mcp/redact.ts tests/mcp-redact.test.ts
git commit -m "feat(mcp): hash project names by default with opt-in reveal"
```

## Task 5: Markdown table renderers

Files:
- Create: src/mcp/tables.ts
- Test: tests/mcp-tables.test.ts

- [ ] Step 1: Write the failing test

Create tests/mcp-tables.test.ts:
