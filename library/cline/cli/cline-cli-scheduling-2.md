---
title: "Scheduling: Examples"
category: cli
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/cli/scheduling.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Scheduling: Examples."
relates_to:
  - by-subject/cline/cli/cline-cli-scheduling.md
---

# Scheduling

> Source: https://docs.cline.bot/cli/scheduling.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Scheduling: Examples.

## Examples

### Daily Standup Summary

```bash theme={"system"}
cline schedule create "Standup prep" \
  --cron "0 8 * * MON-FRI" \
  --prompt "Summarize: (1) PRs merged yesterday, (2) PRs currently in review, (3) open issues assigned to team members." \
  --workspace /path/to/repo
```

### Weekly Dependency Check

```bash theme={"system"}
cline schedule create "Dependency check" \
  --cron "0 10 * * MON" \
  --prompt "Check for outdated npm dependencies. For any with security vulnerabilities, create a branch with the update and open a PR." \
  --workspace /path/to/project
```

### Codebase Health Report

```bash theme={"system"}
cline schedule create "Code health" \
  --cron "0 6 * * MON" \
  --prompt "Analyze the codebase for: (1) files with no test coverage, (2) TODO/FIXME comments older than 30 days, (3) functions longer than 100 lines." \
  --workspace /path/to/project
```

## Routing Results

A [connector](by-subject/cline/cli/cline-cli-connectors.md) can post each run's final reply to a chat. The connector must be running when the run finishes, and the schedule must name the chat.

The simplest way is to create the schedule from the chat itself. Send this to your bot:

```text theme={"system"}
/schedule create "Morning briefing" --cron "0 8 * * *" --prompt "Summarize overnight activity in the repo"
```

The schedule runs in the connector's working directory and posts to that chat.

To create the schedule from a terminal instead, send /whereami in the chat first. It replies with the chat's deliveryAdapter and deliveryThread. Pass them to cline schedule create:

```bash theme={"system"}
cline schedule create "Morning briefing" \
  --cron "0 8 * * *" \
  --prompt "Summarize overnight activity in the repo" \
  --workspace /path/to/repo \
  --delivery-adapter telegram \
  --delivery-thread <deliveryThread>
```

If more than one bot of the same kind is running, add --delivery-bot <bot-username> so that only that bot posts. [Supply-Chain Scan Alerts](https://docs.cline.bot/cli/samples/supply-chain-alerts.md) walks through a complete example.

Scheduling requires the hub. It starts automatically when you create a schedule.
