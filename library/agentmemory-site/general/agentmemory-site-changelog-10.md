---
title: "Changelog: Infrastructure"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Infrastructure."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-9.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-11.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Infrastructure.

## Infrastructure

- CI typechecks src/hooks (npm run typecheck:hooks) and runs docs:check (#1785 by @zack-dev-cm, #1800). The release gate forces the dead-letter capture failure with AGENTMEMORY_RELEASE_GATE_FAIL_OBSERVE__ instead of the session cap (#1766).
- The skills references are generated for MCP over HTTP routes, variables without the AGENTMEMORY_ prefix and the agentmemory --help text, so npm run skills:check catches drift in them (#1845).
- Website: shorter home page with an agent strip, a walkthrough of how a memory is stored and recalled, and install tabs (#1843).

## Issues closed

#1724, #1726, #1727, #1728, #1729, #1730, #1731, #1732, #1736, #1762, #1763, #1764, #1793, #1794, #1795, #1805, #1807, #1808, #1809, #1810, #1819, #1822, #1825, #1828, #1829, #1831, #1833. Partly addressed and still open: #1733 (#1747), #1735 (#1789, #1772), #1741 (#1788), #1815 (#1840), #1820 (#1836).

## [v0.9.33](https://www.agent-memory.dev/changelog\#v0.9.33)

Nov 9, 2026

## Upgrade notes

- agentmemory now pins iii 0.25.1 (engine, iii-sdk and @iii-dev/helpers) with state 0.22.22 and http 0.22.8. The first start after the upgrade installs them (#1634, #1694).
- GET /agentmemory/memories and GET /agentmemory/relations without limit return 413 with a paging hint when the full list is larger than the transport limit, as /semantic and /procedural already did. Use ?limit=N and nextCursor. The viewer and CLI already page (#1636).
- Docker installs: the root and Coolify Compose files now forward AGENTMEMORY_LLM_PROVIDER. A provider key alone does not turn on LLM features; set AGENTMEMORY_LLM_PROVIDER to the provider whose key you configured. Docker installs that set only a key ran without LLM summaries since 0.9.32 (#1700).

## Added

- State scopes above 64 MiB keep working. Whole-scope reads page through state::list_keys instead of one frame, and mesh export pages when given limit or cursor (#1636). The transport cap is 64 MiB, up from 16 MiB (#1634).
- GET /agentmemory/sessions filters by startedAfter, startedBefore, endedAfter and endedBefore (#1527 by @yxtay).
- AGENTMEMORY_SUMMARY_TIMEOUT_MS sets the summary budget for large chunked sessions on slow or local LLMs (default 120 s) (#1689).
- memory_diagnose and memory_heal have a facets category that finds and removes facets whose target was deleted (#1698).
