---
title: "Command reference: JSON output (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Command reference: JSON output (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli-4.md
---

# Command reference

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Command reference: JSON output (cont. 1).

## JSON output (cont. 1)

Since codeburn.export.v3 the JSON export uses fixed camelCase keys on every row (period, date, cost, saved, apiCalls, sessions, inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens, share, ...), and money keys carry no unit: the values are in the active currency, stated once at the top in currency.code. The CSV headers are unchanged. A v2 consumer must rename its keys, for example Cost (USD) to cost and API Calls to apiCalls. New keys can still appear under v3.

When a tool deletes a session's transcript, the session's spend stays in every total through the daily cache. The session itself stays in codeburn sessions and the per-PR report only when it had PR links (copilot and quickdesk keep theirs for 90 days), and it is marked retained: sessions --format json rows carry retained.since, the date CodeBurn first found the transcript missing, the table puts * after the start time, and export adds a retained column to records and sessions.

## Diagnosing detection

When a tool shows zero (or a number that looks wrong), codeburn doctor explains why. It runs fully offline and read-only, and never writes to caches or config.

```bash
codeburn doctor                     # every provider, human-readable table
codeburn doctor --provider opencode # diagnose one provider
codeburn doctor --json              # machine-readable, pipe to jq
```

For each provider it shows the exact directories or databases probed (with any env override such as CLAUDE_CONFIG_DIR, CODEX_HOME, or OPENCODE_DATA_DIR and whether the path exists), how many session files were found, how many of a bounded sample parsed cleanly, the cached file count, and a one-line verdict: OK (n sessions), NOTHING FOUND with the likely cause (directory missing, override points at an empty dir, or the tool is not installed), or ERRORS (n parse failures). A provider that throws is caught and reported as its own error row, never crashing the rest of the report.
