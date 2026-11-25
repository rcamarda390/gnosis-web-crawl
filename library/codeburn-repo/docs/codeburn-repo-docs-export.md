---
title: "Export"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Export."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export-2.md
---

# Export

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Export.

codeburn export writes your usage to files that a spreadsheet or a program can read. It writes either one JSON file or a folder of CSV files.

```bash
codeburn export                                  # a folder of CSV files, named codeburn-YYYY-MM-DD
codeburn export -f json                          # one file, codeburn-YYYY-MM-DD.json
codeburn export -f json --from 2026-04-01 --to 2026-04-30 -o april.json
```

## Options

| Option | Meaning |
|---|---|
| -f, --format <format> | csv (default) or json |
| -o, --output <path> | Where to write. See Output names below |
| --from <date>, --to <date> | A custom range, as local dates (YYYY-MM-DD). Both days are included in full. The export then holds one period instead of three. Without --from, the range starts 6 months back. Without --to, it ends today |
| --provider <provider> | Only one tool, for example claude or codex. Default all |
| --route <route> | Only one billing route: direct, bedrock, openrouter or vertex (direct includes unknown) |
| --billing <mode> | metered or subscription |
| --project <name> | Only projects matching the name. Repeat the flag for more than one |
| --exclude <name> | Leave out projects matching the name. Repeat the flag for more than one |

## Output names

JSON:

- -o report.json writes that file. -o report writes report.json.
- -o some/folder/ (a trailing slash) or -o an existing folder writes codeburn-export-YYYY-MM-DD.json inside it.
- With no -o, the file is codeburn-YYYY-MM-DD.json in the current folder.
- If the target file exists, CodeBurn overwrites it only when its first 4 KB contain the "schema": "codeburn.export.v line. Any other file is refused, and so is an existing folder.

CSV:

- The output is a folder. -o out.csv writes the folder out. With no -o, the folder is codeburn-YYYY-MM-DD.
- If -o is an existing folder that CodeBurn did not create, the files go in a new codeburn-export-YYYY-MM-DD folder inside it.
- Every folder CodeBurn creates holds an empty .codeburn-export marker file. A folder with the marker is emptied and rewritten on the next export. A folder without it, and any existing file, is refused.
- If there is no usage at all, no CSV files are written and the command says No usage data found. The JSON export still writes a valid file with empty lists.

## Which periods the export holds

Without --from and --to, the export has three periods, labeled Today, 7 Days and 30 Days. They are measured in local days of the machine:

| Label | Covers |
|---|---|
| Today | Since local midnight |
| 7 Days | From local midnight 7 days ago until now (8 calendar days) |
| 30 Days | From local midnight 30 days ago until now (31 calendar days) |

With --from or --to, there is one period. Its label is <from> to <to>, for example 2026-04-01 to 2026-04-30. If you leave one side out, the label says all for a missing --from and today for a missing --to.

Only some sections follow every period. The others cover one period only:

| Section | Period it covers |
|---|---|
| summary | Every period |
| periods (daily, activity, models) | Every period, one entry per period |
| projects, sessions, records, tools, mcp, shellCommands | The 30 Days period. With a custom range, the one period of that range |

So a default export has Today and 7 Days totals in summary and periods, but the records list holds the last 30 days. Do not add up records and expect the Today total.
