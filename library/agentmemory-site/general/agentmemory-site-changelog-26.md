---
title: "Changelog: Fixed (cont. 4)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed (cont. 4)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-25.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-27.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed (cont. 4).

## Fixed (cont. 4)

- Project-scope parity: the OpenCode plugin, Hermes plugin, Pi extension, and JSONL replay now resolve project the same way the hooks do (env override, git toplevel basename, cwd basename) instead of sending raw filesystem paths, so the same repository shares one memory bucket across agents (#903, #1135); the filesystem watcher accepts AGENTMEMORY_PROJECT_NAME with the old AGENTMEMORY_PROJECT kept as a deprecated alias; replay handles Windows-recorded paths
- OpenCode file enrichment matches the agent's lowercase tool names, which the previous capitalized set never did
- Viewer surfaces health status from non-2xx health responses (#1046)
- Documented REST endpoint count matches the registered routes again (130)

## [v0.9.28](https://www.agent-memory.dev/changelog\#v0.9.28)

Jul 19, 2026

Patch release: hardens the hook runner against malformed payloads and closes a cross-agent context leak. No breaking changes; drop-in upgrade.

## Security

- Cross-agent memory leak via POST /agentmemory/context ( [#1057](https://github.com/rohitg00/agentmemory/issues/1057)). mem::context and its api::context handler filtered candidate sessions by project only, so under AGENTMEMORY_AGENT_SCOPE=isolated one profile could receive another profile's session observations and summaries whenever they shared a project path — while /search and /smart-search already filtered correctly. mem::context now applies the same agent-scope filter as mem::search ( [#817](https://github.com/rohitg00/agentmemory/issues/817)): explicit agentId pins, wildcard agentId: "*" bypasses, isolated mode falls back to env AGENT_ID, and the call fails closed if isolated mode is on with no resolvable agent id. All three callers (api::context, api::session::start, event::session::started) now forward agentId.

## Fixed

- Hooks crashed with exit code 1 on a null JSON payload ( [#1047](https://github.com/rohitg00/agentmemory/issues/1047)). JSON.parse("null") returns null without throwing, so the existing parse guard passed it through and the first data.session_id access threw a TypeError. Because each hook called main() bare, that became an unhandled rejection and the host CLI (Codex CLI, Claude Code) reported "hook exited with code 1" on every affected tool call. All 13 hook entrypoints now guard if (!data || typeof data !== "object") before dereferencing, and wrap the top-level main() in .catch() so any hook error fails closed (silent exit 0) instead of surfacing to the host tool loop.

## Docs

- Refreshed stale stats in README and AGENTS.md (AGENTS test count 950+ → 1,428+, iii-function count 50+ → 260+) plus the README source-file, LOC, function, and KV-scope counts, and regenerated the website meta snapshot for 0.9.28. Removed the rate-limited star-history chart from the README and all 11 translations.

## [v0.9.27](https://www.agent-memory.dev/changelog\#v0.9.27)

Jun 7, 2026

Wave release closing several breaking regressions reported against v0.9.26, plus an agent-scope isolation security fix, an iii version-pin audit fix, and a benchmark scorecard correction. No breaking changes; drop-in upgrade.

## Security

- AGENTMEMORY_AGENT_SCOPE=isolated not enforced on mem::search / POST /agentmemory/search / memory_recall / recall_context ( [#817](https://github.com/rohitg00/agentmemory/issues/817)). PR #654's isolation work covered smart-search, /memories, /observations, and /sessions but missed the BM25-only recall path. An isolated worker booted with AGENT_ID=B could read agent A's memories via the standard MCP memory_recall tool. mem::search now applies the same filter as smart-search (wildcard agentId: "*" bypasses, explicit agentId pins, isolated mode falls back to env AGENT_ID). recall_context prompt also filters its kv.list memory feed by active agent. Fail-closed: if isolated mode is on and no agent id resolves from any source, the call throws rather than dropping the filter.
