---
title: "Contributing"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/contributing
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Contributing."
relates_to:
---

# Contributing

> Source: https://codeburn.app/docs/contributing · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Contributing.

Everything you need to send a working pull request.

## Prerequisites

- Node.js 22.13 or newer
- npm 10 or newer
- macOS or Linux for full provider coverage
- Optional: Swift 6 toolchain for macOS menubar (mac/)
- Optional: GNOME 45-50 for the GNOME extension (gnome/)

## Setup

```
git clone https://github.com/getagentseal/codeburn
cd codeburn
npm install
```

## Common Commands

| Command | What it does |
| --- | --- |
| npm test | Runs the vitest suite |
| npm run dev -- status | Runs CLI in dev mode against real data |
| npm run build | Bundles litellm pricing, then tsup to dist/cli.js |
| npm run bundle-litellm | Refreshes litellm pricing snapshot |

## Project Layout

```
src/                CLI, parsers, optimize detectors, cache layers
src/providers/      One file per AI tool integration
src/data/           Bundled litellm pricing snapshot
tests/              vitest specs
mac/                Swift menubar app
gnome/              GNOME shell extension
scripts/            Build helpers
```

## Coding Conventions

- TypeScript strict mode. No any without a comment explaining why.
- No bracket-assign on parsed user input in hot paths - enforced by Semgrep in CI.
- Provider parsers must be deterministic. If you read the clock or filesystem outside documented paths, add a fixture-based test.
- Lazy-load heavy native dependencies so users without that provider aren't slowed down.

## Tests

- Each new provider needs a fixture-based test under tests/providers/
- Each new optimize detector needs positive and negative cases in tests/optimize.test.ts
- Changes to the menubar JSON contract need updates in tests/menubar-json.test.ts

## Pull Requests

1. Fork or branch from main
2. Push your branch and open a PR
3. CI runs Semgrep and co-author checks automatically
4. Squash-merge is the default

## Reporting Bugs

File issues at [github.com/getagentseal/codeburn/issues](https://github.com/getagentseal/codeburn/issues). Include codeburn --version, the provider involved, and output with DEBUG=1 if applicable.
