---
title: "Reports"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/reports
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Reports."
relates_to:
---

# Reports

> Source: https://codeburn.app/docs/reports · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Reports.

Generate reports for any time period with flexible date ranges.

## Basic Reports

```
codeburn report                 # interactive: Today, or 7 days when today is empty
codeburn report -p 30days       # rolling 30-day window
codeburn report -p all          # last 6 months
codeburn report -p lifetime     # every recorded session
```

## Date Ranges

Specify exact start and end dates:

```
codeburn report --from 2026-04-01 --to 2026-04-10
codeburn report --from 2026-04-01        # through today
codeburn report --to 2026-04-10          # earliest data through date
```

Either flag alone is valid. Inverted or malformed dates exit with a clear error. In the TUI, the custom range sets the initial load only; pressing 1-6 switches back to predefined periods.

## Shortcut Commands

| Command | Period |
| --- | --- |
| codeburn today | Today only |
| codeburn month | Current calendar month |
| codeburn report -p 30days | Rolling 30-day window |
| codeburn report -p all | Last 6 months |
| codeburn report -p lifetime | All recorded data |

## Provider Filter

Restrict any report to a single provider:

```
codeburn report --provider claude
codeburn today --provider codex
codeburn month --provider cursor
```

## JSON Format

Output reports as structured JSON for scripting:

```
codeburn report --format json
codeburn today --format json
codeburn month --format json
```

See [JSON Output](by-subject/codeburn/general/codeburn-json-output.md) for details on the schema.

[Web Dashboard](by-subject/codeburn/general/codeburn-web.md) [Sessions & Pull Requests](by-subject/codeburn/general/codeburn-sessions.md)
