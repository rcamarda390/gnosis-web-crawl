---
title: "Yield"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/yield
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Yield."
relates_to:
---

# Yield

> Source: https://codeburn.app/docs/yield · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Yield.

Track productive vs. reverted/abandoned spend by correlating sessions with git commits.

codeburn yield output

## Usage

```
codeburn yield                   # last 7 days (default)
codeburn yield -p today          # today only
codeburn yield -p 30days         # last 30 days
codeburn yield -p month          # this calendar month
```

## Categories

| Category | Meaning |
| --- | --- |
| Productive | Commits from this session landed in main |
| Reverted | Commits were later reverted |
| Abandoned | No commits near session, or commits never merged |

## How It Works

Yield correlates AI sessions with git commits by timestamp. It looks at commits made during or shortly after each session and checks whether they ended up in main, were reverted, or were never merged.

## Requirements

- Must be run from inside a git repository
- Needs git history on the current branch
