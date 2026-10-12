# Command-Line Options

Complete reference for all CodeBurn CLI commands and flags.

## Commands

### Reports & dashboards

| Command | Description | Key flags |
| --- | --- | --- |
| `codeburn` / `codeburn report` | Interactive usage dashboard (opens on Today, 7 days when today is empty) | `-p/--period, --day, --from/--to, --provider, --format, --project, --exclude, --refresh` |
| `codeburn today` | Today's usage dashboard | `--provider, --format, --project, --exclude, --refresh` |
| `codeburn month` | This month's usage dashboard | `--provider, --format, --project, --exclude, --refresh` |
| `codeburn overview` | Plain-text, copy-pasteable usage overview (default: this month) | `-p/--period, --from/--to, --provider, --project, --exclude, --no-color` |
| `codeburn status` | Compact status output (today + month) | `--format, --scope, --provider, --project, --exclude, --period, --day, --from/--to, --days, --no-optimize, --no-timeline` |
| `codeburn export` | Export usage data to CSV or JSON | `-f/--format, -o/--output, --from/--to, --provider, --project, --exclude` |
| `codeburn web` | Open the local web dashboard in your browser | `-p/--period, --from/--to, --provider, --project, --exclude, --port, --no-open` |

### Analysis

| Command | Description | Key flags |
| --- | --- | --- |
| `codeburn models` | Per-model token + cost table, optionally exploded by task or agent | `-p/--period, --from/--to, --provider, --task, --by-task, --by-agent, --top, --min-cost, --no-totals, --format` |
| `codeburn sessions` | Full per-session usage report | `-p/--period, --from/--to, --provider, --format, --by-pr, --by-work-unit, --no-pager` |
| `codeburn optimize` | Find token waste and get exact fixes, with optional interactive apply | `-p/--period, --from/--to, --provider, --format, --json, --apply, --yes, --dry-run, --only` |
| `codeburn compare` | Compare two AI models side-by-side | `-p/--period, --provider, --format, --model-a, --model-b` |
| `codeburn audit` | Token audit: raw provider token fields vs. CodeBurn's displayed totals | `-p/--period, --from/--to, --provider, --format` |
| `codeburn yield` | Track which AI spend shipped to main vs. reverted/abandoned _(experimental)_ | `-p/--period, --provider, --format` |
| `codeburn spend` | Emit model x project spend flow data | `-p/--period, --from/--to, --provider, --format` |
| `codeburn context [session]` | Context token breakdown per session: what fills the window, by role, block type, and tool _(experimental)_ | `--list, --full, --json, --provider` |
| `codeburn codex-tps [session]` | Retrospective Codex generated-tokens/sec estimate from rollout checkpoints _(experimental)_ | `--json, --limit, --watch` |
| `codeburn doctor` | Per-provider detection status: paths probed, sessions found, parse health | `--provider, --json, --no-color` |

### Pricing & plans

| Command | Description | Key flags |
| --- | --- | --- |
| `codeburn budget` | Set spend budgets and check current spend against them | `--daily, --weekly, --monthly, --list, --remove, --check` |
| `codeburn plan [set|reset] [id]` | Show or configure a subscription plan for overage tracking | `--format, --monthly-usd, --provider, --reset-day` |
| `codeburn quota` | Live provider capacity: the quota windows of every coding tool you are signed in to on this machine | `--format, --no-color` |
| `codeburn currency [code]` | Set display currency | `--symbol, --reset` |
| `codeburn model-alias [from] [to]` | Map an unknown provider model name to a canonical one for pricing | `--remove, --list, --format` |
| `codeburn price-override [model]` | Override or add local model pricing (USD per 1M tokens) | `--input, --output, --cache-read, --cache-creation, --remove, --list, --format` |
| `codeburn model-savings [local] [baseline]` | Track a local model as "savings" against a paid baseline instead of cost | `--remove, --list` |
| `codeburn proxy-path [path]` | Mark a project directory as routed through a subscription-backed LLM proxy | `--remove, --list, --format` |

### Sharing & devices

| Command | Description | Key flags |
| --- | --- | --- |
| `codeburn share [status]` | Securely share this device's usage with your other devices | `--port, --pair, --always, --format` |
| `codeburn devices [scan|add|rm]` | Combined usage across your paired devices | `--pin, -p/--period, --port, --format` |
| `codeburn identity` | Show this device's identity for sharing | `--format` |

### Integrations & maintenance

| Command | Description | Key flags |
| --- | --- | --- |
| `codeburn menubar` | Install and launch the macOS menu bar app | `--force` |
| `codeburn mcp` | Run a Model Context Protocol server (stdio) exposing usage + savings to AI agents | — |
| `codeburn antigravity-hook <install|uninstall>` | Install or remove exact Antigravity CLI usage capture | `--force` |
| `codeburn sync <setup|push|auto|status|logout|reset>` | Sync AI usage telemetry to a remote OTLP endpoint | `setup <url>; push --since, --dry-run, --attribution; auto <enable|run|status|disable>; reset --confirm` |
| `codeburn guard <install|uninstall|status|refresh|allow>` | Opt-in, removable session-time hooks for Claude Code (budget caps, openers, yield checkpoint) | `install --global, --project, --statusline; allow [sessionId]` |
| `codeburn act <list|undo|apply-model|report>` | Review and undo changes CodeBurn has applied | `list --json; undo [id] --last, --force; apply-model <project>; report --json` |

## Global Flags

`--verbose` and `--timezone` are program-level: pass them before the subcommand, e.g. `codeburn --timezone Asia/Tokyo report`. The rest are per-command flags supported by most reporting commands.

| Flag | Description |
| --- | --- |
| `--verbose` | Print warnings to stderr on read failures and skipped files |
| `--timezone <zone>` | IANA timezone for date grouping (e.g. Asia/Tokyo, America/New\_York) |
| `--provider <name>` | Filter to a single provider |
| `--project <name>` | Filter to matching projects (repeatable) |
| `--exclude <name>` | Exclude matching projects (repeatable) |
| `--from <date>` | Start date (YYYY-MM-DD) |
| `--to <date>` | End date (YYYY-MM-DD) |
| `-p, --period <period>` | Preset period (today, week, 30days, month, all, lifetime) |
| `--format <fmt>` | Output format (varies by command: tui, json, csv, markdown, etc.) |
| `--refresh <seconds>` | Auto-refresh interval in seconds on dashboard commands (default 60, minimum 60; 0 disables) |

## Models Flags

Additional flags for `codeburn models`.

| Flag | Description |
| --- | --- |
| `--by-task` | One row per (provider, model, task) instead of one row per (provider, model) |
| `--by-agent` | One row per (provider, model, agent); Claude subagent transcripts only |
| `--top <n>` | Show only the top N rows by cost |
| `--min-cost <usd>` | Hide rows below this cost threshold |
| `--task <type>` | Filter to a specific task category (e.g. feature, debugging, refactoring) |
| `--no-totals` | Suppress the footer totals row |
| `--format <fmt>` | Output format: table, markdown, json, csv |
