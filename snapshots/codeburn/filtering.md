# Filtering

Filter reports by project, provider, or date range.

## Project Filters

Case-insensitive substring matching on project names:

```
codeburn report --project myapp
codeburn report --exclude myapp
codeburn report --exclude myapp --exclude tests
codeburn month --project api --project web
codeburn export --project inventory
```

`--project` and `--exclude` work on all commands and can be combined with `--provider`.

## Provider Filter

```
codeburn report --provider claude
codeburn today --provider codex
codeburn export --provider cursor
codeburn optimize --provider claude
```

## Date Range

```
codeburn report --from 2026-04-01 --to 2026-04-10
codeburn report --from 2026-04-01        # through today
codeburn report --to 2026-04-10          # earliest through date
```

Either flag alone is valid. Inverted or malformed dates exit with a clear error.

## Period Presets

| Flag | Period |
| --- | --- |
| `-p today` | Today |
| `-p week` | Last 7 days |
| `-p 30days` | Last 30 days |
| `-p month` | Current calendar month |
| `-p all` | Last 6 months |
| `-p lifetime` | All recorded sessions |

## Dashboard Behavior

In the TUI, `--from`/`--to` set the initial load only. Pressing `1`-`6` switches back to predefined periods. If multiple providers have data, press `p` to toggle between them.
