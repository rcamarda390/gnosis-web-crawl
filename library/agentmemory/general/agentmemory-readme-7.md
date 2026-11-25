---
title: "agentmemory README: Try it in 30 seconds"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Try it in 30 seconds."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-6.md
  - by-subject/agentmemory/general/agentmemory-readme-8.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Try it in 30 seconds.

## Try it in 30 seconds

```bash
# Terminal 1: start the server
npx -y @agentmemory/agentmemory@latest

# Terminal 2: seed sample data and see recall in action
npx -y @agentmemory/agentmemory@latest demo
```

demo seeds 3 realistic sessions (JWT auth, N+1 query fix, rate limiting) and runs searches against them. Keyless installs disable vectors, so the mem::search keyword queries should hit through BM25 while database performance optimization can return zero. smart-search may additionally return structural graph matches when graph data exists. To make the semantic query find the N+1 fix through vectors, set EMBEDDING_PROVIDER=local, restart, and allow the first model download to finish.

Open http://localhost:3113 to watch the memory build live.

## Validate a fresh install and restart persistence

With the server running, check health, the viewer and status:

```bash
curl -fsS http://localhost:3111/agentmemory/livez
curl -fsS http://localhost:3111/agentmemory/health
curl -fsS -o /dev/null http://localhost:3113/
npx -y @agentmemory/agentmemory@latest status
```

status reports server health, provider and embedding mode, capture delivery, and recovery state. Save a probe and confirm it is searchable. Protected REST requests require the daemon secret. If you configured AGENTMEMORY_SECRET, use that value in this terminal; otherwise load the generated local secret:

```bash
read -r AGENTMEMORY_SECRET < "$HOME/.agentmemory/secret"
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

Then run npx -y @agentmemory/agentmemory@latest stop, start the canonical command again in Terminal 1, wait for /agentmemory/livez, and repeat the search. The probe must still be returned. If you selected a custom --data-dir, pass the same directory on the restart.

## Everyday commands

Install and setup live in Install above (the first run walks you through it). Day to day:

```bash
agentmemory                    # start the server
agentmemory stop               # stop it cleanly
agentmemory status             # health, providers and recovery state
agentmemory capture            # inspect capture inbox and offline spool
agentmemory capture --drain    # replay queued observations
agentmemory connect <agent>    # connect another agent
agentmemory doctor             # interactive diagnostics + fix prompts
agentmemory remove             # uninstall everything we created
```
