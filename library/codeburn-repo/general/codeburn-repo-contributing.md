---
title: "Contributing to CodeBurn"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CONTRIBUTING.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Contributing to CodeBurn."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-contributing-2.md
---

# Contributing to CodeBurn

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CONTRIBUTING.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Contributing to CodeBurn.

Thanks for your interest. This document covers what you need to know to send a working pull request.

## Prerequisites

- Node.js 22.15.0 or newer (engines.node in package.json).
- npm 10 or newer (ships with recent Node).
- macOS or Linux for full provider coverage. Windows works for most providers but Cursor / Antigravity development is easier on macOS.
- Optional: Swift 6 toolchain if you are touching the macOS menubar (mac/).
- Optional: GNOME 45 or newer if you are touching the GNOME extension (gnome/).

## Setup

```bash
git clone https://github.com/getagentseal/codeburn
cd codeburn
npm install
```

There is no separate build step required to run the dev CLI. npm run dev loads
tsx through Node's --import flag and runs src/cli.ts directly. The command
works with npm's default shell on Windows, macOS, and Linux; no shell configuration
or extra environment assignment is required. Deprecation warnings are suppressed
for this invocation, and any existing NODE_OPTIONS are retained.

Use -- to pass CLI arguments through npm. For a quick setup check that does not
scan your session history, run:

```bash
npm run dev -- --version
npm run dev -- status --help
```

## Common Commands

| Command | What it does |
|---|---|
| npm test | Runs the vitest suite under tests/, excluding the four serial lock suites. |
| npm run test:locks | Runs the four parallelism-sensitive cache-refresh-lock suites serially. |
| npm run test:watch | Same scope as npm test, in watch mode. |
| npm run dev -- status | Runs the CLI in dev mode against your real data. |
| npm run build | Builds the CLI and dashboard from the checked-in pricing catalogs without mutating tracked source files. |
| npm run bundle-litellm | Explicitly refreshes the checked-in pricing catalogs from their upstream sources. Review and commit the resulting data changes separately. |

To test a specific suite, run vitest directly with a path:

```bash
npx vitest run tests/providers/codex.test.ts
```

npm test is scoped to tests/ on purpose. The Electron app under app/ carries its
own vitest config and its own jsdom dependency in app/node_modules; letting vitest's
default glob reach those specs from a root install fails with
ERR_MODULE_NOT_FOUND: jsdom. To run the app's tests, install and run them from app/.

## What to Read Before Editing

- docs/architecture.md for the high-level codebase map.
- docs/providers/<name>.md for the provider you intend to change.
- RELEASING.md if you are touching version bumps or the release pipeline.
- SECURITY.md for the disclosure policy.

## Project Layout

```
src/                CLI, parsers, optimize detectors, cache layers
src/providers/      One file per AI tool integration
src/data/           Bundled litellm pricing snapshot
tests/              vitest specs
mac/                Swift menubar app
gnome/              GNOME shell extension
scripts/            Build helpers (litellm bundle)
```

See docs/architecture.md for a fuller map.

## Coding Conventions

- TypeScript strict mode is on. Do not introduce any without a comment explaining why.
- Avoid bracket-assign (obj[key] = value) on parsed user input in hot paths inside src/providers/ and src/parser.ts. There is a Semgrep rule (.semgrep/rules/no-bracket-assign-hot-paths.yml) enforced in CI that will fail your PR if you do. Use a Map or an explicit allowlist instead.
- Provider parsers must be deterministic given the same input. If you read the system clock or the filesystem outside the documented session paths, add a fixture-based test.
- New providers go through src/providers/index.ts. Lazy-load anything that pulls a heavy native dependency (sqlite, protobuf) so users without that provider are not slowed down.
