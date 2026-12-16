---
title: "agentmemory changelog and release notes: Security"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Security."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-15.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Security.

## Security

Cross-agent memory leak via POST /agentmemory/context. Under AGENTMEMORY_AGENT_SCOPE=isolated, one profile could receive another profile's session observations and summaries whenever they shared a project path. mem::context now applies the same agent-scope filter as search: explicit agentId pins, wildcard bypasses, isolated mode falls back to env AGENT_ID, and the call fails closed when no agent id resolves.

## Bug fixes

* Hooks crashed with exit code 1 on a null JSON payload. All 13 hook entrypoints now guard malformed payloads and fail closed (silent exit 0) instead of surfacing "hook exited with code 1" to the host agent.

June 7, 2026

Wave release closing breaking regressions, an agent-scope isolation security fix, and graph scalability work. Drop-in upgrade.

## Security

Agent-scope isolation not enforced on the BM25 recall path. An isolated worker could read another agent's memories via memory_recall. mem::search now applies the same agent filter as smart-search, fail-closed.

## Updates

* All data lost on agentmemory stop followed by restart — fixed. Shutdown order inverted so index and audit flushes commit before the engine dies; the "Memories persisted to disk" message now reflects actual disk state.
* Graph endpoints no longer time out on 75K+ node corpora. Extraction paths went O(1) via side-indexes; graph/stats and the hot query path serve from a precomputed snapshot. New POST /agentmemory/graph/snapshot-rebuild and POST /agentmemory/graph/reset endpoints.
* --instance N CLI flag. Runs multiple daemons side by side; each instance takes a 100-port block, and --port now relocates the streams and engine ports too.

May 26, 2026

Stability and ecosystem wave: three install-breaking bugs closed (npm install ERESOLVE, non-OpenAI base URLs, Claude bridge path), six runtime bugs fixed end-to-end.

## New features

* Three new agent integrations: Qwen Code, Antigravity, and Kiro.
* AGENT_ID scope for multi-agent setups, the foundation of per-agent memory isolation.
* Port mapping documented — the 3111/3112/3113 quartet and how --port derives it.

May 19, 2026

Quality and integration wave, eleven PRs.

## New features

Native OpenCode plugin with full Claude Code hook parity (community contribution by @cl0ckt0wer).

## Bug fixes

Windows usernames with spaces, CJK IME composition in the viewer, large sessions failing at the LLM context limit, lessons invisible to smart-search, AGENTMEMORY_DROP_STALE_INDEX silently ignored from the env file, non-TTY onboarding crashes, and slow boot-time index rebuilds on large corpora.

May 15, 2026

DevEx overhaul rebuilding the first-run experience.

## New features

* agentmemory connect <agent> — automated native-plugin install, launched with 8 agents.
* Interactive onboarding — splash, agent grid, provider picker, smart-defaults preferences.
* doctor v2 — interactive Fix/Skip prompts plus --all auto-fix for CI.
* agentmemory remove — clean uninstall with a destruction-plan confirmation.

The same-day v0.9.16 follow-up added the 5-port ready panel and wired onboarding through the same connect adapters.

May 9, 2026

Search-recall correctness patch, and the release that pinned iii-engine to v0.11.2 — newer engines moved to a worker model agentmemory hasn't been refactored for, so startup refuses to adopt them. The pin still stands; AGENTMEMORY_III_VERSION overrides it at your own risk. Also: hard guard against silent vector-index corruption, BM25 indexing fixed for memory_save, and four Hermes plugin fixes.

April 18, 2026

Visibility and correctness milestone: landing site, filesystem connector, standalone MCP now talks to the running server instead of a private store, health checks stop crying wolf, and the audit trail closes its last gap.

April 12, 2026

Six security fixes for default deployments — users on v0.8.1 or earlier should upgrade immediately. Also growth features and a README redesign. Details in the [GitHub changelog](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md).
