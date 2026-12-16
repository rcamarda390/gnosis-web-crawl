---
title: "agentmemory changelog and release notes: Packages"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Packages."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-7.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-9.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Packages.

## Packages

\* \*\*@agentmemory/pi 0.1.1\*\* includes the full lesson read by id and project scope fix. pi install npm:@agentmemory/pi installs it.
\* \*\*@agentmemory/fs-watcher 0.2.0\*\* is the first watcher release since April. Previews redact PEM private keys and JWTs, requests carry the server secret by default, watched paths stay inside the configured roots, and linked git worktrees file under the main checkout's project.

## Known issues

\* \*\*Windows, from iii 0.25.0:\*\* each start opens empty console windows that close on stop, and agentmemory stop takes about a minute. Tracked in [iii-hq/iii#2430](https://github.com/iii-hq/iii/issues/2430).
\*\*October 26, 2026\*\*
The runtime moves to iii 0.25.0 and Worker Compose. This release also adds native Oh My Pi support, an installable pi package, built-in DeepSeek Harness capture, paged exports, and compression recovery. Session summaries cover whole sessions again.
### Upgrade notes
\* \*\*Stop your old instance first.\*\* Use its installed CLI, then restart with the same instance, port and data directory. File state, the daemon secret and Docker volumes are preserved. See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md) and [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).
\* \*\*Custom engine configs are retired.\*\* The CLI no longer reads iii-config.yaml, AGENTMEMORY\_III\_CONFIG or AGENTMEMORY\_USE\_DOCKER. Docker uses the shared deployment image. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) and [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* \*\*Viewer updates use authenticated SSE\*\* on the REST port. Port 3112 is no longer used. agentmemory console now prints migration guidance. See [Viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md).
\* \*\*Narrative recall returns structured JSON through MCP.\*\* Read the text field for the narrative. See [Recall](by-subject/agentmemory-site/docs/agentmemory-site-docs-recall.md).
\* \*\*Graph compaction is deferred.\*\* Run POST /agentmemory/graph/compact during maintenance. See [Provenance](by-subject/agentmemory-site/docs/agentmemory-site-docs-provenance.md).
\* Re-run agentmemory connect pi --with-mcp or agentmemory connect omp --with-mcp to refresh paths and skills. Migrate DSH hook-bridge installs with agentmemory connect dsh --with-hooks --force.

## New features

\* \*\*Oh My Pi integration.\*\* Native recall, capture, memory tools and optional MCP, with an offline capture queue. See [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md).
\* \*\*Installable pi package.\*\* @agentmemory/pi bundles the compiled extension and shared skills. See [pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md).
\* \*\*Native DeepSeek Harness capture.\*\* Prompts, tool calls and replies are captured with privacy filtering and offline recovery. No separate package is needed. See [Connectors](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md).
\* \*\*Cursor workspace resolution.\*\* Hooks now map to the correct project, and stop events are delivered reliably. See [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md).
\* \*\*Paged exports.\*\* Use collectionLimit, collectionOffset and collections through REST and MCP. Partial exports cannot be imported with strategy: "replace". See [Exports](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md).
\* \*\*Compression recovery.\*\* Captures stay searchable when model compression fails. Inspect and retry with agentmemory compression. See [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md).
\* \*\*Assistant replies are captured.\*\* Hooks now store the agent's final reply for each turn.
\* \*\*Codex skills plugin.\*\* A skills-only Codex plugin is available for the public plugin directory. See [Codex CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md).
