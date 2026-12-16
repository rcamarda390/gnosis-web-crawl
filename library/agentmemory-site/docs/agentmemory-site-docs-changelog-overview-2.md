---
title: "agentmemory changelog and release notes: agentmemory changelog and release notes (continued 2)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: agentmemory changelog and release notes (continued 2)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-3.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: agentmemory changelog and release notes (continued 2).

## agentmemory changelog and release notes (continued 2)

\* \*\*AGENTMEMORY\_SECRET is never sent over plain HTTP to a remote host.\*\* With a secret set and a non-loopback http:// URL, the CLI (status, doctor, and other commands), MCP REST proxy and @agentmemory/mcp, agentmemory-fs-watcher, OpenCode capture plugin, Claude Code plugin bridge, and hooks all refuse instead of sending the bearer token in clear text. Use an https:// URL or a loopback tunnel. Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 keep working. http://localhost.:3111 (trailing dot) no longer counts as loopback for the plugin bridge. OpenClaw, Hermes, and Oh My Pi still only warn unless AGENTMEMORY\_REQUIRE\_HTTPS=1. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
\* \*\*Automatic graph index upgrade to compact schema 5.\*\* On a synthetic graph where each record cites 32 observations, the index takes about 2.6 KB per graph record instead of 19.1 KB in 0.9.34. At startup, agentmemory automatically rebuilds a ready or building index from 0.9.34 or earlier in the new layout without a command, removing old index data record by record first so disk and worker memory do not grow past their starting size. Keyword search, vector search, and capture keep working while graph retrieval rebuilds, interrupted rebuilds resume on the next start, and deferred cascade-update runs replay once ready. A paused index or one with an unrecovered graph transaction still needs agentmemory graph-index migrate --allow-legacy-scan. Version 0.9.34 and earlier cannot read schema 5, so a downgrade needs a rebuild. See [First start after an upgrade](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).

## agentmemory changelog and release notes (continued 3)

\* \*\*agentmemory stop --force verifies process identity.\*\* stop, remove, and doctor restart fixes signal only a process verified as the iii engine or agentmemory worker. A process known to be something else, such as Docker Desktop's com.docker.backend holding a published port, is never signalled, even with --force; --force now only covers a PID whose identity cannot be read (such as a foreground worker started with extra arguments on macOS). See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md).
\* \*\*OpenRouter retries incomplete answers once.\*\* When an OpenRouter completion hits the token limit or returns blank, agentmemory retries once with max(4096, 2 × MAX\_TOKENS) tokens (capped at 16384) within the same deadline. Set OPENROUTER\_RETRY\_INCOMPLETE=false to disable it. OPENROUTER\_REASONING\_EFFORT (max, xhigh, high, medium, low, minimal, or none) sends OpenRouter's reasoning: { effort } field. See [LLM provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* \*\*status and doctor flag a non-persistent state store.\*\* For a managed engine, agentmemory status prints State store:  and exits 1 when state is kept in memory only (non-file state adapter, relative file\_path, or no store file appeared after the flush window). agentmemory doctor reports the same as state-store-not-persistent. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).

## agentmemory changelog and release notes (continued 4)

\* \*\*Lessons and replay.\*\* Replay import keeps whole sentences, re-importing the same session no longer reinforces its lessons, and re-importing a transcript without sessionId merges into its earlier session. A lesson with no reinforcements at the 0.05 confidence floor, including one saved by hand, is retired by the decay sweep. memory\_diagnose and memory\_heal handle the lessons category (categories: ["lessons"], with dryRun: true to preview) to reset older pinned fragments so decay retires them. See [Crystals and replay](by-subject/agentmemory-site/docs/agentmemory-site-docs-crystals-and-replay.md) and [Memory types](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md).
