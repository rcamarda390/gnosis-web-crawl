---
title: "CodeBurn Architecture"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-2.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture.

A map of the codebase. Read this once before opening a non-trivial PR.

## Three Surfaces

CodeBurn is one Node.js CLI plus three ambient GUI clients that shell out to it.

```
+---------------------------+      +-----------------+
| mac/     (Swift)          | ---> |                 |
+---------------------------+      |  src/cli.ts     |
| windows/ (Rust + React)   | ---> |  (the CLI)      |
+---------------------------+      |                 |
| gnome/   (JavaScript)     | ---> |  status         |
+---------------------------+      |  --format       |
                                   |  menubar-json   |
                                   +-----------------+
                                            |
                                            v
                               +----------------------------+
                               | session files on disk      |
                               | (JSONL, SQLite, protobuf)  |
                               +----------------------------+
```

The macOS menubar (mac/), the Windows tray app (windows/), and the GNOME extension (gnome/) all invoke codeburn status --format menubar-json --period <p> and parse the JSON. They do not share code with the CLI; they only depend on its output contract.

## CLI (src/)

src/cli.ts is the Commander.js entry point. The bin field in package.json points at dist/cli.js. Twelve commands are registered:

| Command | Line | Purpose |
|---|---|---|
| report | 274 | Default. Interactive Ink TUI dashboard. |
| status | 358 | Compact text status, plus --format menubar-json for clients. |
| today | 524 | Today-only view of report. |
| month | 542 | Month-only view of report. |
| export | 560 | CSV or JSON dump of usage data. |
| menubar | 621 | Downloads and launches the macOS menubar bundle. |
| currency | 636 | Sets display currency. |
| model-alias | 687 | Maps an unknown model name to a known one for pricing. |
| plan | 737 | Configures a subscription plan for overage tracking. |
| optimize | 857 | Runs all 14 waste detectors. |
| compare | 870 | Compares two models side by side. |
| yield | 882 | Tracks which sessions shipped to main vs. were reverted (experimental). |

## Pipeline

```
provider.discoverSessions()
        |
        v
provider.createSessionParser(source, seenKeys)
        |
        v   yields ParsedProviderCall (see src/providers/types.ts)
        |
        v
src/parser.ts: parseAllSessions()
        |
        v   aggregates into ProjectSummary[]
        |
        v
src/daily-cache.ts: aggregate per day, persist
        |
        v
output formatter (Ink TUI, JSON, or menubar-json)
```

src/parser.ts is the central aggregator. Public exports: parseAllSessions, filterProjectsByName, extractMcpInventory. It owns the dedup Set (seenKeys) that is passed into every provider parser so a turn that surfaces in two providers (Claude logs vs. Cursor mirror, for instance) is counted once.
