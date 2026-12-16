---
title: "agentmemory changelog and release notes: New features"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: New features."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-2.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-4.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features.

## New features

\* \*\*AGENTMEMORY\_GRAPH\_BUDGET\_MS\*\* sets how long a search waits for its graph leg, in whole milliseconds from 100 to 10000 (default 500). When the budget runs out, mem::search returns graph\_skipped: true and mem::smart-search returns graphSkipped: true. Compose, docker-compose.yml, Coolify, and worker-compose.yaml forward it. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md).
\* \*\*OpenRouter reasoning effort and incomplete-answer retry\*\* via OPENROUTER\_REASONING\_EFFORT and OPENROUTER\_RETRY\_INCOMPLETE. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).
\* \*\*lessons category in memory\_diagnose and memory\_heal\*\* to find and reset older replay-imported fragment lessons pinned with inflated reinforcements.
\* \*\*End-to-end QA benchmarks.\*\* npm run eval:longmemeval:qa, npm run eval:locomo, and npm run eval:beam run LongMemEval-S, LoCoMo-10, and BEAM end to end with pinned, SHA256-checked datasets and official judges.

## Bug fixes

\* \*\*Capture:\*\* different prompts sharing one prompt\_id are each stored instead of dropping the second as a duplicate, session-end back-fills match live capture event IDs and preserve `` markup, and the session-end hook streams transcripts and stops at 50 prompts (cutting peak memory on a 67 MB transcript from 319 MB to 63 MB).
\* \*\*CLI:\*\* inline # comments in .env values are stripped while quoted # is kept; agentmemory connect parses JSON with comments and trailing commas (such as Zed's settings.json) and preserves existing settings; the generated Compose project refuses a relative data dir, and Windows qualifies --data-dir / AGENTMEMORY\_DATA\_DIR with a drive and ignores APPDATA without a drive or UNC prefix. A stale iii.pid no longer prevents stop from reaching an orphaned worker.
\* \*\*Graph and search:\*\* mem::remember duplicate checks search only memories, avoiding observations crowding out candidates (p50 save on an 84,640-doc store dropped from 2,654 ms to 474 ms). GET /agentmemory/graph/query and /agentmemory/graph/stats return 500 with the real error on timeout or state failure; only a missing graph function returns 503.
\* \*\*Reflect and lessons:\*\* Jaccard clustering in mem::reflect uses an integer term index and yields to the event loop every 20 ms (60,000 facts cluster in under a second instead of \~89 s). Replay lesson extraction ignores trigger words inside identifiers, wiki links, and code, handles CommonMark list-item code fences and escaped brackets, and runs facet cleanup under the lesson lock.
\* \*\*Providers:\*\* OpenAI models that reject max\_tokens retry once with max\_completion\_tokens within the original deadline. Blank OpenRouter answers report whether the token limit or reasoning-only output caused them.
\* \*\*REST:\*\* POST /agentmemory/consolidate validates project (non-empty string) and minObservations (positive integer), returning 400 for invalid values and 500 on run failure.

## Bug fixes (cont. 1)

\* \*\*Hooks:\*\* hooks fall back to AGENTMEMORY\_URL in ~/.agentmemory/.env (with the HTTPS rule still enforced), and PreToolUse reads file names from Codex apply\_patch calls for enrichment.
\* \*\*Pi:\*\* memory\_health, /agentmemory-status, and the status bar report what the health probe actually saw (auth needed, wrong route, server error, timeout, DNS failure, or connection failure) instead of calling every failure "unreachable". See [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md).
\* \*\*Windows:\*\* the Hermes provider mirrors native memory writes using msvcrt when fcntl is unavailable, hints print ~/.agentmemory/.env, and Codex plugin packaging falls back to tar.exe when zip is absent.
\*\*November 28, 2026\*\*
MCP clients can now connect to agentmemory by URL, and a stdio MCP server with its own AGENT\_ID keeps that name on what it saves. Long sessions keep their late observations, reflection stays inside a time budget, and many search, capture, and compression fixes landed.
