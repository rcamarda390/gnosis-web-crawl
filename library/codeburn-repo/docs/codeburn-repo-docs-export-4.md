---
title: "Export: CSV"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Export: CSV."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-export-3.md
---

# Export

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/export.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Export: CSV.

## CSV

The CSV folder holds one table per file. All files are UTF-8 with a header row.

| File | Same data as |
|---|---|
| summary.csv | summary |
| daily.csv | periods[].daily, all periods in one table |
| activity.csv | periods[].activity, all periods in one table |
| models.csv | periods[].models, all periods in one table |
| records.csv | records |
| projects.csv | projects |
| sessions.csv | sessions |
| tools.csv | tools |
| mcp.csv | mcp |
| shell-commands.csv | shellCommands |
| README.txt | A short description of the files, the currency and the periods |
| .codeburn-export | An empty marker file. See Output names |

Differences from JSON:

- Most headers are words, for example API Calls, Share (%) and Cost (USD). The currency code in the money headers follows your currency setting. records.csv and the last columns of sessions.csv (subagentType, model, retained) use the JSON key names instead. Read columns by header name.
- daily.csv and sessions.csv have no costBasis column. records.csv does.
- A column is written when the first row has the key. The optional records.csv columns supplementary, estimated, unpriced and retained are always there, empty when false. listCost and identity appear only in the cases given above.
- A text value that starts with =, +, -, @, a tab or a carriage return gets a ' in front, so a spreadsheet does not run it as a formula.
- Numbers have at most 8 decimals and never use an exponent.

## Currency

Every money value is already converted to the currency you set with codeburn currency. The JSON states it once in currency.code, with the rate that was used. The default is USD, with a rate of 1.

## Size

Long histories make big files. A JSON export or records.csv can reach hundreds of MB. Read them with a streaming parser, and do not load the whole file into one string.

## Privacy

The export holds counts, costs, timestamps, model names, project names, session ids, and tool, MCP server and shell command names. It never holds prompts, replies, code or file contents. It is written to your disk only. Check it before you share it, because project names and session ids can say what you work on.

## Format versions

Every JSON export starts with a schema field. It changes when a field is removed, renamed, or changes meaning. Read schema first, and ignore fields you do not know.

- codeburn.export.v2 added the currency object.
- codeburn.export.v3 gave every row fixed camelCase keys, for example apiCalls and cost. Version 2 used the CSV headers as keys, such as API Calls and Cost (USD), and the money key changed with your currency. The currency is now stated once, in currency.code. The CSV headers did not change.

New fields can appear under the same schema value.
