---
title: "Changelog: Added"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-11.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-13.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added.

## Added

- iii installs itself on Windows. A fresh agentmemory on win32 downloads the pinned iii zip, checks its SHA-256 and extracts it with the system tar.exe, falling back to PowerShell Expand-Archive (#1670).
- MCP tools carry readOnlyHint and destructiveHint annotations, and the plugin README states what the hooks record, where it is kept and how to delete it. Privacy policy: https://agent-memory.dev/privacy (#1664).
- memory_lesson_save accepts sourceIds (#1661).
- agentmemory is listed in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972) for Codex (skills; pair with agentmemory connect codex), the Hermes plugin catalog and ClawHub. For Hermes and OpenClaw, install with hermes plugins install agentmemory or openclaw plugins install clawhub:agentmemory; the README and the Hermes and OpenClaw guides describe both routes beside agentmemory connect.
- Each published release builds a linux/amd64 and linux/arm64 image and pushes it to Docker Hub as ghumarerohit/agentmemory:<version>; latest follows the highest stable version (#1677).
- The MCP stdio shim records why it exits in mcp-crash.log in the data directory (owner-only, rotated at 1 MiB) and saves its fallback store before writing to stderr (#1662, #1674).

## Fixed

- Worker Compose starts on native Windows. Worker commands, the worker PATH and project ownership checks with \\?\ and 8.3 paths are fixed; agentmemory stop waits long enough for every worker (#1641). The launcher retries a slow iii --version probe and never waits on a hidden install prompt (#1658). doctor does not prompt without a terminal or with CI set (#1671). status and stop output no longer include iii SDK debug lines (#1672).
- Boot no longer races the state worker. agentmemory waits up to 120 s for the state worker to register before boot reads, and the keyword rebuild keeps retrying, so a slow start no longer leaves vector recovery paused or the keyword index empty until restart (#1627 by @cbsincool, #1626 by @Tyxiel, #1660).
- A stale Worker Compose PID reused by an unrelated process after a reboot no longer causes a start crash loop (#1622 by @pei711).
- The Docker image keeps the optional dependencies that local embeddings need (#1651 by @mothieras).
- Slot tools are hidden and return 503 when AGENTMEMORY_SLOTS is off (#1659).
- Search: CJK queries recall core observations again (#1553 by @akushonkamen); scoped smart-search fills short pages from a deeper window (#1669 by @dmazhukov); project-filtered recall excludes unscoped memories (#1647 by @reevesc88); search responses keep the original memory type (#1646 by @reevesc88).
- An OpenAI reply cut off at max_tokens fails over instead of being stored as the result (#1495 by @Rex57).
- Orphaned index generations are reclaimed (#1256 by @inix-x), and the MCP graph stats resource reads a bounded snapshot instead of listing the whole graph (#1260 by @inix-x).
- Facet tags are removed when lessons are deleted or observations forgotten (#1642 by @xh123637). The session sweep skips rows without an id (#1645 by @dmazhukov). Hook truncation keeps surrogate pairs whole (#1598 by @dmazhukov).
