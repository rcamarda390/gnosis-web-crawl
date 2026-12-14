---
title: "agentmemory README: Validate a fresh install and restart persistence"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Validate a fresh install and restart persistence."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-8.md
  - by-subject/agentmemory/general/agentmemory-readme-10.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Validate a fresh install and restart persistence.

## Validate a fresh install and restart persistence

With the server running, check health, the viewer and status:

```bash
curl -fsS http://localhost:3111/agentmemory/livez
curl -fsS -o /dev/null http://localhost:3113/
npx -y @agentmemory/agentmemory@latest status
```

status reports server health, provider and embedding mode, capture delivery, and recovery state. Save a probe and confirm it is searchable. Protected REST requests require the daemon secret. If you configured AGENTMEMORY_SECRET, use that value in this terminal; otherwise load the generated local secret:

```bash
if [ -z "${AGENTMEMORY_SECRET:-}" ]; then
  read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
fi
```

```bash
curl -fsS -X POST http://localhost:3111/agentmemory/remember \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H 'Content-Type: application/json' \
  -d '{"content":"agentmemory restart persistence probe","concepts":["install-check"]}'

curl -fsS -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $AGENTMEMORY_SECRET" \
  -H 'Content-Type: application/json' \
  -d '{"query":"restart persistence probe","limit":5}'
```

On a fresh test instance, run npx -y @agentmemory/agentmemory@latest stop. Start the server again in Terminal 1, wait for /agentmemory/livez, then repeat the search. Compare the result’s obsId with the original saved memory ID. Reuse the same --instance, --port and --data-dir settings.

## Everyday commands

Install and setup live in Install above (the first run walks you through it). Day to day:

```bash
agentmemory                    # start the server
agentmemory stop               # stop it cleanly
agentmemory status             # health, providers and recovery state
agentmemory capture            # inspect capture inbox and offline spool
agentmemory capture --drain    # replay queued observations
agentmemory compression --session <id>  # inspect pending or failed compression
agentmemory graph-index status           # check graph index readiness
agentmemory connect <agent>    # connect another agent
agentmemory doctor             # interactive diagnostics + fix prompts
agentmemory remove --keep-data # review the uninstall plan after stopping the server
```

## Session Replay

Open Replay in the viewer and select a recorded session. The timeline shows the prompts, tool calls, results and responses retained by your integration. Press space to play or pause, use the arrows to step through events, or adjust playback speed from 0.5x to 4x.

To bring in older Claude Code JSONL transcripts:

```bash
# Scan the default ~/.claude/projects directory
npx -y @agentmemory/agentmemory@latest import-jsonl

# Or import a single file
npx -y @agentmemory/agentmemory@latest import-jsonl ~/.claude/projects/-my-project/abc123.jsonl
```

The daemon must be running. Directory scans default to 200 files; use --max-files <N> (up to 1,000) or import one subdirectory at a time. Imported sessions appear alongside native sessions in Replay. Transcripts are indexed for search and marked with origin channel import; session processing can also produce crystals and lessons.

> Heads-up if you rely on import-jsonl as your primary capture path: Claude Code's cleanupPeriodDays (in ~/.claude/settings.json, default 30) auto-deletes JSONL transcripts older than that window from ~/.claude/projects/. If you install agentmemory fresh on a months-old Claude Code history, anything older than 30 days is already gone before the first import. Either run import-jsonl on a cron, raise cleanupPeriodDays to something higher, or wire the auto-capture hooks (the default plugin install path) so each turn lands in agentmemory while the session is live and the JSONL cleanup stops mattering.
