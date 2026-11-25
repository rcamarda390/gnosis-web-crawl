---
title: "Command reference: Filtering"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Command reference: Filtering."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli-5.md
---

# Command reference

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Command reference: Filtering.

## Filtering

```bash
codeburn report --project myapp                  # show only projects matching "myapp"
codeburn report --exclude myapp                  # show everything except "myapp"
codeburn report --exclude myapp --exclude tests  # exclude multiple projects
codeburn month --project api --project web       # include multiple projects
codeburn export --project inventory              # export only "inventory" project data
```

Filter by provider, project, or exact date range. The --project and --exclude flags work on every reporting command and can be combined with --provider. A plain word matches a project's name or path as a case-insensitive substring, so --project my-company also covers my-company-kit and its worktrees. An absolute path selects that one project and anything inside it, so --exclude /Users/me/work/my-company leaves the sibling /Users/me/work/my-company-kit alone. A leading ~ is expanded against your home directory, so a quoted '~/work/my-company' selects the same project as the path the shell would have expanded. An absolute POSIX path is case-sensitive, the same rule that decides project identity everywhere else (/Users/me/Vault and /Users/me/vault are two projects); a Windows drive or UNC path folds case. An absolute path that matches no project in the period you asked for is reported on stderr, since it would otherwise leave a total that looks right.

```bash
codeburn report --from 2026-04-01 --to 2026-04-10   # explicit window
codeburn report --from 2026-04-01                    # this date through today
codeburn report --to 2026-04-10                      # earliest data through this date
```

Either flag alone is valid. Inverted or malformed dates exit with a clear error. In the TUI, the custom range sets the initial load only; pressing 1 through 6 switches back to predefined periods.

## JSON output

report, today, and month support --format json to output the full dashboard data as structured JSON to stdout:

```bash
codeburn report --format json             # 7-day JSON report
codeburn today --format json              # today's data as JSON
codeburn month --format json              # this month as JSON
codeburn report -p 30days --format json   # 30-day window
```

The JSON includes all dashboard panels: overview (cost, calls, sessions, cache hit %), daily breakdown, projects (with avgCostPerSession), models with token counts, activities with one-shot rates, core tools, MCP servers, and shell commands. Pipe to jq for filtering:

```bash
codeburn report --format json | jq '.projects'
codeburn today --format json | jq '.overview.cost'
```

For lighter output, use status --format json (today and month totals only), optimize --format json (setup health, findings, and copy-paste fixes), yield --format json (productive/reverted/abandoned/ambiguous spend), or file exports (export -f json).

Every dollar says where it came from. Each record in export -f json and records.csv has a costBasis: recorded is the tool's own figure, calculated is measured tokens at published prices, estimated is tokens guessed from content length, included is $0 a subscription already paid for, and unpriced is $0 for a model with no known price. Sessions and days in the JSON export, sessions --format json rows and their subagents, and the MCP get_usage totals carry costBasis as the share of cost that is recorded, calculated or estimated, from 0 to 1, with zero shares left out. Keys like this can be added under the same schema string, so read fields by name.
