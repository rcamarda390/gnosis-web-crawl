---
title: "Changelog: Fixed (cont. 1)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-14.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-16.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 1).

## Fixed (cont. 1)

- Session summaries cover the whole session again (#745). 0.9.30 completed a session on the first per-turn Stop and ignored every later end, so summaries and graph extraction stopped at turn 1. mem::observe now reopens a completed session when new observations arrive, the Stop hook sends final: false so the session stays open, and an idle finalizer completes it once nothing has happened for AGENTMEMORY_FINALIZE_IDLE_MS (default 2 minutes). SessionEnd, the CLI and the OpenCode plugin send final: true and complete at once; a request without the flag behaves as before. The sweep summarizes a session before marking it abandoned (#737).
- The Devin plugin captures sessions. A plugin install loaded hooks/hooks.json, whose capitalized Claude Code matchers never match Devin's tool names and whose extra events Devin rejects, so capture never fired. plugin/hooks.json now carries the six Devin hooks with lowercase matchers, and Devin loads it first. Verified on Devin CLI 3000.11.3: one session recorded session start, prompt, tool use and session end.
- Summaries are incremental.mem::summarize keeps a watermark (coveredThrough) and summarizes only the observations captured since the last run, merging them into the stored summary with one reduce call. A session end with nothing new costs no LLM call, and the reflect, graph and skill fan-out is skipped for it.

## Changed

- Publishing verifies the exact gated tarballs. The workflow checks SHA512 integrity and signed provenance against the source repository, workflow, ref and commit before accepting an existing version or completing publication. Conflicting artifacts fail instead of being skipped.
- Shared agent skills now describe the current runtime, credential discovery, native integrations and capture limits. The README and translations link to current setup, storage and upgrade guidance.
- The Devin plugin manifest adds a display name and logo, says it is for Devin CLI and Devin Desktop only, and runs @agentmemory/mcp at the release version instead of the latest one. npm run docs:sync moves that pin on each version bump.
- @agentmemory/mcp pins the exact matching @agentmemory/agentmemory release instead of a ~ range, so an installed shim never resolves a newer runtime than the one it was published with.

## [v0.9.30](https://www.agent-memory.dev/changelog\#v0.9.30)

Oct 6, 2026

Scale, durability and safety release. The iii engine moves from 0.11.2 to 0.22.1. The stores that grew without bound on shared daemons (graph provenance, the audit log, the vector index, the viewer stream backlog) are bounded and heal themselves at boot. Capture is durable end to end: the server accepts each observation into a persistent inbox with a restart-safe event id, and hooks keep an offline spool while the server is down. Vectors survive a force-kill through a pending log. The REST API requires auth by default. Redis becomes an opt-in state backend, and the viewer is rebuilt around one snapshot plus live stream events with a Health page backed by GET /agentmemory/status. Every publish now goes through a release gate that installs the packed tarballs and runs capture and recovery against them. Contributions from david-waltermire, a652, cbsincool, dmazhukov and Tyxiel, with earlier work by DaveCole, Srinath279, joyjit and cristianbdev carried into merged PRs.
