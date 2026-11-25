---
title: "Status & Export"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/status-export
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Status & Export."
relates_to:
---

# Status & Export

> Source: https://codeburn.app/docs/status-export · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Status & Export.

Quick status checks and data exports for scripting and integrations.

## Status

A compact one-liner showing today and month totals:

```
codeburn status
codeburn status --format json
```

The menubar-json format is used by the macOS menu bar and GNOME extension:

```
codeburn status --format menubar-json --period today
codeburn status --format menubar-json --scope combined   # local + paired devices
codeburn status --format menubar-json --day 2026-08-15   # single day
codeburn status --format menubar-json --days 2026-08-10,2026-08-15
codeburn status --format menubar-json --no-optimize      # skip optimize findings, faster
codeburn status --format menubar-json --no-timeline      # skip the granular timeline, faster
```

## Export

Export usage data as CSV or JSON files:

```
codeburn export                 # CSV with today, 7d, 30d
codeburn export -f json         # JSON export
codeburn export -o report.csv   # custom output path
```

## Combining with Filters

Both commands work with provider and project filters:

```
codeburn status --provider claude
codeburn export --project myapp
codeburn export --provider cursor -f json
```

## Output Formats

| Command | Formats | Default |
| --- | --- | --- |
| report, today, month | tui, json | tui |
| status | terminal, menubar-json, json | terminal |
| export | csv, json | csv |
| plan | text, json | text |
