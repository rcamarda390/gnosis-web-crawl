---
title: "Changelog: Docs and internal"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Docs and internal."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-20.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-22.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Docs and internal.

## Docs and internal

- agent-memory.dev is rebuilt around use cases and sourced proof: agent sessions showing what memory changes, a view of the 1,571 tokens the next session gets out of a month of history, live GitHub and all-time npm numbers, and new /benchmarks, /security, /privacy, /changelog and /vs comparison pages. It ships robots.txt, a sitemap, llms.txt and llms-full.txt, and link previews now point at agent-memory.dev instead of a parked domain.
- npm run docs:sync and npm run docs:check keep the documented counts and versions in README, the translated READMEs and AGENTS.md in step with the code.
- The README documents auth by default, request rules, file path roots, the capture inbox and spool, and the pending vector log (#1460, #1462, #1467).
- The README, the config skill reference and agentmemory --help document AGENTMEMORY_III_CONFIG and the engine bind address, including the Docker engine config (#1472).
- Code and tests no longer cite issue or PR numbers (#1469).
- The index_persist audit gating suite is restored against bucketed persistence and monthly audit scopes (#1477), originally written by dmazhukov in #1182.
- Unit tests grew from about 1,700 to more than 2,400.
- Dependabot no longer proposes iii-sdk bumps; the engine pin and the SDK move together by hand (#1396). dotenv 18.0.3 (#1430) and @types/node 26.6.2 (#1401, #1400).
- The deploy Dockerfiles refuse to build when III_VERSION and III_SDK_VERSION differ (#1396).
- Thanks to MarvinFS (discussion #1358), inix-x, sbynode-ux, ErikBPF and cmondragon023, whose measurements and earlier PRs shaped the scaling work.

## [v0.9.29](https://www.agent-memory.dev/changelog\#v0.9.29)

Aug 16, 2026

Release wave in two parts. Recall quality: hybrid ranking reaches the primary recall path, lessons get a real index, every record learns where it came from, the knowledge graph populates keyless, and agent scoping threads through all save paths — plus connector parity for pi and Codex, a new DeepSeek Harness connector, current provider model defaults, and a viewer clarity pass. Foundation: the .env file now applies everywhere, imports become searchable, consolidation runs on session stop, twelve MCP-only agents get activated on connect, and every capture surface agrees on what "project" means. No breaking changes; read the upgrade notes for behavior changes you will notice.

## Upgrade notes

- ~/.agentmemory/.env values that were silently ignored by most modules now take effect on boot. If that file has stale entries from past experiments, review it before upgrading.
- agentmemory connect <agent> now writes a short memory-usage guideline into the agent's native rules file (Cursor, Cline, Continue, Zed, Warp, Kiro, Gemini CLI, Qwen, OpenCode, Droid, Copilot CLI, Antigravity) so MCP-only agents actually call the memory tools. Pass --no-guidelines to opt out.
- Installs with an LLM key now run consolidation and crystallization on session stop (previously they never fired), debounced to once per 5 minutes (AGENTMEMORY_CONSOLIDATION_COOLDOWN_MS).
- Local embeddings re-download once after the @huggingface/transformers migration (different model cache directory). Model IDs are unchanged.
