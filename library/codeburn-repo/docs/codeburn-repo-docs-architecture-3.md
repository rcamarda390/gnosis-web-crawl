---
title: "CodeBurn Architecture: Cache Layers"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture: Cache Layers."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-4.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture: Cache Layers.

## Cache Layers

Three caches under ~/.cache/codeburn/ (override with CODEBURN_CACHE_DIR):

| File | Owner | Invalidation |
|---|---|---|
| codex-results.v<n>.json | src/codex-cache.ts | mtimeMs + sizeBytes per Codex .jsonl. Unsuffixed codex-results.json is adopted when versions match and never overwritten. |
| cursor-results.v<n>.json | src/cursor-cache.ts | Resolved database path plus combined modification time and size of the Cursor SQLite db and its WAL, when present. Unsuffixed cursor-results.json is adopted when versions match and never overwritten. |
| daily-cache.json | src/daily-cache.ts | Tracks lastComputedDate; new days are backfilled, old days are reused. |

All three use atomic write (temp file + rename) and write with mode 0o600. All three carry a numeric version field; bumping it forces a recompute next run.

The session cache (src/session-cache.ts) sits beside them as a directory of per-provider-month shards. A date-ranged query reads only the shards whose months can contribute a turn to that range; CODEBURN_CACHE_SCOPE=all turns that off and reads every shard, whatever the range. It is a read policy only — it is not part of any provider's env fingerprint, so setting or unsetting it never invalidates the cache.

## Optimize Detectors

src/optimize.ts exports 20 detectors. Each returns a WasteFinding | null. They are composed by runOptimize() which collects findings, ranks them by impact, and returns them with WasteAction objects (paste-to-CLAUDE.md, paste-to-session-opener, prompt-now, edit shell config).

| Detector | Line | What it catches |
|---|---|---|
| detectJunkReads | 428 | Reads into node_modules, .git, dist, etc. |
| detectDuplicateReads | 477 | Re-reads of the same file in a session. |
| detectMcpToolCoverage | 795 | MCP servers with many tools but low usage. |
| detectUnusedMcp | 855 | MCP servers configured but never invoked. |
| detectBloatedClaudeMd | 944 | CLAUDE.md files past a healthy size. |
| detectLowReadEditRatio | 987 | Edit-heavy sessions with too few prior reads. |
| detectCacheBloat | 1048 | High cache_creation_input_tokens. |
| detectGhostAgents | 1124 | Defined but never-invoked Claude agents. |
| detectGhostSkills | 1154 | Defined but never-invoked skills. |
| detectGhostCommands | 1184 | Defined but never-invoked slash commands. |
| detectBashBloat | 1228 | Shell output limit set above the recommended 15K chars. |
| detectLowWorthSessions | 1405 | Sessions with cost but no edits or git delivery. |
| detectContextBloat | 1512 | Input:output token ratio above 25:1. |
| detectSessionOutliers | 1558 | Sessions costing more than 2x the project average. |

## Output Formats

| Command | --format choices | Default |
|---|---|---|
| report, today, month | tui, json | tui |
| status | terminal, menubar-json, json | terminal |
| export | csv, json | csv |
| plan | text, json | text |

The macOS menubar and GNOME extension consume menubar-json. src/menubar-json.ts defines the contract; tests/menubar-json.test.ts pins it.

## Providers (src/providers/)

Every provider implements the Provider interface in src/providers/types.ts:

```ts
type Provider = {
  name: string
  displayName: string
  modelDisplayName(model: string): string
  toolDisplayName(rawTool: string): string
  discoverSessions(): Promise<SessionSource[]>
  createSessionParser(source: SessionSource, seenKeys: Set<string>): SessionParser
}
```

src/providers/index.ts registers providers across two tiers:

- Eager: claude, cline, cline-cli, codewhale, codebuff, codex, copilot, devin, droid, dsh, gemini, hermes, ibm-bob, kilo-code, kiro, kimi, kimicode, lingtai-tui, mistral-vibe, mux, openclaw, openclaude, open-design, pi, omp, qwen, quickdesk, zerostack, grok, grokbot, amp, command-code. Imported at module load.
- Lazy: antigravity, forge, goose, cursor, opencode, cursor-agent, crush, warp, vercel-gateway, zcode, zed. Imported via dynamic import() so the heavy dependencies (SQLite, protobuf, network clients) do not touch users who do not have those tools installed.

Both lists hit the same getAllProviders() aggregator. A failed lazy import is silent and excludes that provider from the run.
