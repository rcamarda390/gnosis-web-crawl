---
title: "Budgets"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/budget
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Budgets."
relates_to:
---

# Budgets

> Source: https://codeburn.app/docs/budget · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Budgets.

Spend limits for the day, week, and month, checkable from a script.

## Usage

```
codeburn budget --monthly 200    # set a monthly budget
codeburn budget --daily 15       # set a daily budget
codeburn budget --weekly 60      # set a weekly budget
codeburn budget                  # list configured budgets
codeburn budget --list           # same
codeburn budget --remove daily   # remove one budget
codeburn budget --check          # compare current spend, exit 1 if over
```

## Flags

| Flag | Description |
| --- | --- |
| --daily <amt> | Daily spend budget |
| --weekly <amt> | Weekly spend budget |
| --monthly <amt> | Monthly spend budget |
| --list | List configured budgets |
| --remove <period> | Remove one budget: daily, weekly, or monthly |
| --check | Check current spend and exit 1 if any budget is over |

Amounts are in the active display currency (see [Plans & Currency](by-subject/codeburn/general/codeburn-plans.md)) and must be greater than zero. Multiple setters can be passed in one call.

## Checking From CI or a Script

--check prints one line per configured budget with spend, limit, percentage, and a state of OK, WARN (at 80% or more), or OVER. It prints every configured budget, then exits 1 if any is over, so it drops straight into a pre-commit hook, a cron job, or a CI step:

```
codeburn budget --check || echo "over budget"
```

## Where Budgets Show Up

Configured budgets also feed codeburn overview, which shows spend against the budget for the period it is reporting.

## Storage

Budgets live in ~/.config/codeburn/config.json. The command prints the config path after every change.
