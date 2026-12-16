---
title: "agentmemory changelog and release notes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-2.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes.

> Weekly product updates for agentmemory, including new agent integrations, capture and recall improvements, MCP tools, REST API changes, and bug fixes.

Follow along with what's new in agentmemory. For the full commit-level history, see the [CHANGELOG on GitHub](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md).

December 13, 2026

0.9.36 preview. These notes cover the source build. Check [published releases](https://github.com/rohitg00/agentmemory/releases) before using the new features with an installed package.

* Terminal clients. Install the [Grok Build TUI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-grok-build.md) or [Kimi Code CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kimi-code.md) plugin, or the [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md) or [legacy Gemini CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-gemini-cli.md) extension. [Verify a handoff](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md) with a fresh marker and the same project in both clients. Background capture stays off.
* Private and team workspaces. Give each worker a [scoped token](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md) for project records, hybrid search and leased jobs. Personal memories stay separate. The [skills bundle](by-subject/agentmemory-site/docs/agentmemory-site-docs-skills.md) includes a workspace guide.
* Before upgrading. Check AGENTMEMORY_INJECT_CONTEXT in [configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md). Shared hooks now honor the installer setting when the agent environment leaves it unset. The [viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md) keeps a secret in the current tab unless you choose to remember it.
* Operations. Limit the [Compose worker heap](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) with AGENTMEMORY_WORKER_HEAP_MIB. Cleanup and consolidation now process observations in bounded batches.

## agentmemory changelog and release notes (continued 1)

See the [full changelog](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md) for retrieval, evaluation and backup changes.

December 6, 2026

The populated platform data directory is no longer shadowed by a legacy ./data folder, AGENTMEMORY_SECRET is never sent over plain HTTP to a remote host, and older graph indexes upgrade automatically to a compact layout (schema 5). stop --force verifies process identity, OpenRouter retries incomplete answers once and supports OPENROUTER_REASONING_EFFORT, status and doctor check state store persistence, and reflection no longer stalls the worker.

### Upgrade notes

## agentmemory changelog and release notes (continued 2)

* Platform data directory wins once populated. When the platform data dir (for example ~/Library/Application Support/agentmemory on macOS or %APPDATA%\agentmemory on Windows) holds sessions or memories, the CLI uses it even when the current folder has a legacy ./data store, and warns that the second store is ignored. Pass --data-dir or set AGENTMEMORY_DATA_DIR to select the legacy one. When the platform store is missing or empty, the legacy store is still used with a one-time warning, and a capture spool left in an ignored legacy folder is still drained. See [Where data lives](by-subject/agentmemory-site/docs/agentmemory-site-docs-resource-use.md).
* AGENTMEMORY_SECRET is never sent over plain HTTP to a remote host. With a secret set and a non-loopback http:// URL, the CLI (status, doctor, and other commands), MCP REST proxy and @agentmemory/mcp, agentmemory-fs-watcher, OpenCode capture plugin, Claude Code plugin bridge, and hooks all refuse instead of sending the bearer token in clear text. Use an https:// URL or a loopback tunnel. Without a secret, plain-HTTP LAN and Docker URLs such as http://agentmemory:3111 keep working. http://localhost.:3111 (trailing dot) no longer counts as loopback for the plugin bridge. OpenClaw, Hermes, and Oh My Pi still only warn unless AGENTMEMORY_REQUIRE_HTTPS=1. See [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
