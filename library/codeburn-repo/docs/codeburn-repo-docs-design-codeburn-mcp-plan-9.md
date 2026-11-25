---
title: "CodeBurn MCP Server — Implementation Plan: Task 6: MCP server (tools, schemas, handlers, coalescing) (cont. 4)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn MCP Server — Implementation Plan: Task 6: MCP server (tools, schemas, handlers, coalescing) (cont. 4)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-8.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-mcp-plan-10.md
---

# CodeBurn MCP Server — Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-mcp-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn MCP Server — Implementation Plan: Task 6: MCP server (tools, schemas, handlers, coalescing) (cont. 4).

## Task 6: MCP server (tools, schemas, handlers, coalescing) (cont. 4)

> If the installed SDK rejects the raw-shape inputSchema/outputSchema (object of zod validators), wrap each in z.object({ ... }) — the in-memory test in Step 4 will surface this immediately. Likewise, if InMemoryTransport's import path differs, it is exported from @modelcontextprotocol/sdk/inMemory.js in v1.

- [ ] Step 4: Run to verify pass

Run: npx vitest run mcp-server
Expected: PASS (5 tests).

- [ ] Step 5: Commit

```bash
git add src/mcp/server.ts tests/mcp-server.test.ts
git commit -m "feat(mcp): get_usage + get_savings tools with annotations, schemas, coalescing"
```

## Task 7: Wire the codeburn mcp command

Files:
- Modify: src/main.ts (add command + stdout guard)

- [ ] Step 1: Add the command

In src/main.ts, alongside the other .command(...) registrations (e.g. after the status block), add:

```ts
program
  .command('mcp')
  .description('Run a Model Context Protocol server (stdio) exposing usage + savings to AI agents')
  .action(async () => {
    // stdout MUST carry only JSON-RPC; route stray logs to stderr.
    console.log = ((...args: unknown[]) => process.stderr.write(args.join(' ') + '\n')) as typeof console.log
    const { startStdioServer } = await import('./mcp/server.js')
    await startStdioServer(version)
  })
```

(version is already in scope at main.ts:30.)

- [ ] Step 2: Build

Run: npm run build
Expected: succeeds. src/mcp/server.ts is reachable from the main.ts import graph (via the dynamic import), so tsup bundles it; the @modelcontextprotocol/sdk and zod imports stay external (Task 1).

- [ ] Step 3: Smoke-test the built server over stdio

Run:
```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"smoke","version":"1"}}}' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | node dist/cli.js mcp 2>/dev/null | head -2
```
Expected: two JSON-RPC result lines on stdout; the second lists get_usage and get_savings. No non-JSON noise on stdout (warnings, if any, went to stderr).

- [ ] Step 4: Verify the SDK is external in the bundle

Run: node -e "const s=require('fs').readFileSync('dist/main.js','utf8'); console.log('McpServer source inlined?', /class McpServer/.test(s))"
Expected: McpServer source inlined? false (it's imported from node_modules at runtime, not bundled).

- [ ] Step 5: Commit

```bash
git add src/main.ts
git commit -m "feat(mcp): add 'codeburn mcp' stdio command with stdout guard"
```

## Task 8: Full suite + final verification

Files: none (verification)

- [ ] Step 1: Run everything

Run: npx tsc --noEmit && npm test && npm run build
Expected: typecheck clean; all tests pass (incl. the pre-existing suite — parity preserved); build succeeds.

- [ ] Step 2: Manual end-to-end against real data (optional but recommended)

Run: node dist/cli.js mcp then, in another shell, point a local MCP client (or the smoke command from Task 7) at it and call get_usage {"period":"today"} and get_savings {"period":"last_7_days"}. Confirm tables render and project names are hashed.

- [ ] Step 3: Commit any cleanup

```bash
git add -A && git commit -m "chore(mcp): final verification" || echo "nothing to commit"
```

## Deferred (not in v1 — see spec §10 and note below)

- Per-provider graceful degradation (degraded[]). The spec (§5/§8) called for allSettled per-provider isolation. That requires changing the shared parseAllSessions loop (parser.ts:2133), which every command uses — out of scope for v1 to avoid destabilizing the parser. v1 handles failures at the tool boundary (isError: true with the message). A malformed provider aborting a scan is a pre-existing behavior shared with the status/menubar path, not introduced here. *This is the one intentional deviation from the committed spec.*
- HTTP/SSE transport, compare_periods, MCP prompts/resources, README + registry listings.
