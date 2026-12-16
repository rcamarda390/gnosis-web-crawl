---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-7.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-9.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed.

## Fixed

- Search and indexes: superseded and wiped memories leave the search index (#1704 by @DimitriChrysafis). Flow-compressed and auto-paged memories are indexed, so they are searchable (#1709 by @DimitriChrysafis, #1811). Keyword index sessions that failed to load at boot are retried in the background (#1755). Graph queries keep their bounded matches when the byte budget runs out instead of returning nothing (#1767 by @zack-dev-cm). Compact smart-search uses the indexed memoryType instead of reading each memory (#1761 by @reevesc88). Scoped recall skips session reads it does not need (#1723 by @reevesc88). Lesson recall applies its filters before the candidate limit (#1721 by @Mike-Animal-Counseling). mem::insight-list keeps only the requested top results while paging (#1783 by @zack-dev-cm).
- Memory safety: the governance delete, evict, auto-forget and retention delete paths hold the mem:remember lock (#1746). The auto-forget contradiction pass only compares memories in the same project and agent scope, and image references are released only after the memory delete succeeds (#1744). Snapshots fail when a state read fails instead of saving a partial snapshot (#1768 by @DimitriChrysafis). mem::relate and the auto-forget supersede step run under the mem:remember lock, so related ids and superseded flags are not lost when two writers touch the same memory (#1824 by @orshih6).

## Fixed (cont. 1)

- Capture: the spool drain keeps files it could not read instead of deleting them (#1748). Empty observations skip compression (#1771 by @DimitriChrysafis). OpenCode sends a stable event ID, so replayed capture events are stored once (#1751 by @gezerui888). Durable capture replays do a point read before listing the session (#1773 by @zack-dev-cm). A 404 from the HTTP worker during a stop or restart no longer deletes the live observation and the spool: only agentmemory's own rejection and 413 are permanent, and 401, 403 and 404 keep the record for a later retry (#1808). Hooks no longer write the spool into a project that has a legacy data/ folder, and the spool an earlier version left there is still read (#1810). A daemon with a custom data directory drains the folder the hooks write to (#1809). A drain replay keeps a record queued when its durability copy could not be written. Capture clears the pending compression marker when the session cap removes the observation source (#1812). Tool observations keep the subagent id and type that Claude Code hooks send (#1818 by @jtl4098).
- Providers: a half-open circuit breaker lets one probe through instead of every caller (#1749). Provider wrappers keep optional vision support (#1798 by @zack-dev-cm). Summary recovery honors the compression opt-in (#1770 by @zack-dev-cm). The Claude Agent SDK fallback no longer overrides a configured provider key; a key that EMBEDDING_PROVIDER reads does not count (#1762).
