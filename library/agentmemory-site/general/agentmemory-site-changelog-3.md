---
title: "Changelog: Upgrade notes"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Upgrade notes."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-2.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-4.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Upgrade notes.

## Upgrade notes

- Data directory. When the platform data dir (for example ~/Library/Application Support/agentmemory on macOS or %APPDATA%\agentmemory on Windows) holds sessions or memories, the CLI uses it even when the folder you start from has a legacy ./data store. Before, the legacy store in the current folder won without a word, so a populated store looked empty. Each start now warns that the second store is ignored; pass --data-dir or set AGENTMEMORY_DATA_DIR to pick the legacy one. When the platform store is missing or empty, the legacy store is still used, with a one-time warning that the choice depends on the current folder. A capture spool left in an ignored legacy folder is still drained (#1877, fixes #1857 reported by @nickdesi, based on #1859 by @DimitriChrysafis).
- AGENTMEMORY_SECRET is never sent over plain HTTP to a remote host. With a secret set and an http:// URL that is not loopback (localhost, 127.0.0.0/8, ::1), the CLI, the MCP REST proxy and @agentmemory/mcp, the fs-watcher and the OpenCode capture plugin now refuse instead of sending the bearer in clear text. The Claude Code plugin bridge and the hooks already refused and now use the same rule. Use an https:// URL or a loopback tunnel, such as SSH to http://localhost:3111. status, doctor and the other CLI commands exit 1 with that message before sending any request, so doctor no longer runs its checks or repairs against such a URL. MCP tool calls fail with the message instead of falling back to the local in-memory store, agentmemory-fs-watcher exits, and the OpenCode plugin logs it once and sends nothing. Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 work as before. http://localhost.:3111 (trailing dot) no longer counts as loopback for the plugin bridge. The OpenClaw, Hermes and omp integrations still only warn unless AGENTMEMORY_REQUIRE_HTTPS=1 (#1883, supersedes #1779 by @DimitriChrysafis).

## Upgrade notes (cont. 1)

- Graph retrieval indexes upgrade to a compact layout (schema 5) at startup. On a synthetic graph where each record cites 32 observations, the index takes about 2.6 KB per graph record instead of 19.1 KB in the 0.9.34 layout. At startup, agentmemory rebuilds a ready or building index from 0.9.34 or earlier in the new layout without a command. It first removes the old index data record by record, without listing the index scopes, then builds the new index, so disk and worker memory do not grow past their starting size. Graph retrieval is unavailable until the rebuild finishes; keyword search, vector search and capture keep working, and an interrupted rebuild continues at the next start. A paused index, or one with an unrecovered graph transaction, still needs agentmemory graph-index migrate --allow-legacy-scan. A migration that replaces any earlier build now removes that build's data too. When a rebuilt index becomes ready, cascade-update runs that were deferred because the index was unavailable run again, so graph facts of memories superseded during the rebuild are marked stale. 0.9.34 and earlier cannot read the new layout, so a downgrade needs a rebuild. See docs/reliability/graph-index-migration.md (#1855, #1884, fixes #1854 reported by @jkph99-netizen, with Windows data from @7889545).
- agentmemory stop --force no longer signals other programs.stop, remove and the doctor restart fixes signal only a process verified as the iii engine or the agentmemory worker. A process known to be something else, such as Docker Desktop's com.docker.backend holding a published port, is never signalled, even with --force; --force now only covers a PID whose identity cannot be read. On macOS, ps cannot show argument boundaries, so a foreground worker started with extra arguments (for example agentmemory --port ...) cannot be verified and needs stop --force. Workers that the CLI starts in the background are stopped as before (#1879, fixes #1151 reported by @pwflint).
