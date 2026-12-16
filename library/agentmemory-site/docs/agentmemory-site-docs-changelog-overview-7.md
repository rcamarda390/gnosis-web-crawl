---
title: "agentmemory changelog and release notes: New features"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: New features."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-6.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-8.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features.

## New features

\* \*\*Windows installs the engine for you.\*\* The first start downloads the pinned iii zip, checks its SHA-256, and extracts it without prompting. See [Windows and WSL](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* \*\*MCP tool annotations.\*\* Every tool is marked read-only, destructive, or open-world so clients can ask before changes. See [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
\* \*\*memory\_lesson\_save accepts sourceIds\*\* to record where a lesson came from.
\* \*\*MCP shim crash log.\*\* The stdio shim writes unexpected exits to mcp-crash.log in the data directory and saves its fallback store before it exits. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).
\* \*\*Privacy policy.\*\* What agentmemory stores, where, for how long, and how to delete it: [agent-memory.dev/privacy](https://agent-memory.dev/privacy).
\* \*\*Official Codex listing.\*\* Agent Memory's skills are in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins\_6ac50a1b89948191906ff15c72357972); pair them with agentmemory connect codex. See [Codex CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md).
\* \*\*Official Hermes and OpenClaw listings.\*\* Install from the [Hermes plugin catalog](https://hermes-agent.nousresearch.com/marketplace/agentmemory) with hermes plugins install agentmemory, or from [ClawHub](https://clawhub.ai/plugins/agentmemory) with openclaw plugins install clawhub:agentmemory. See [Hermes](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) and [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md).
\* \*\*Docker Hub image.\*\* Each release publishes ghumarerohit/agentmemory: and latest for linux/amd64 and linux/arm64. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

## Bug fixes

\* Worker Compose starts on native Windows, recognizes its own project on a second start, and stop waits long enough for every worker.
\* A slow launcher check of the iii binary is retried, and the CLI no longer waits on a hidden install prompt.
\* agentmemory doctor never prompts without a terminal or with CI set.
\* agentmemory status and stop output no longer include engine debug lines.
\* A reused process ID after a reboot no longer blocks startup.
\* AgentMemory waits up to 120 seconds for the state worker before boot reads, and the keyword rebuild retries, so a slow start no longer leaves search partial or vector recovery paused.
\* The Docker image keeps the on-device embedding packages, so EMBEDDING\_PROVIDER=local works in containers.
\* Memory slot tools are hidden from MCP when AGENTMEMORY\_SLOTS is off and return a clear 503 instead of a server error.
\* Scoped smart-search fills its page from a wider window when filters leave it short.
\* Chinese, Japanese, and Korean queries find records written in those languages.
\* Project-filtered recall leaves out memories that belong to no project.
\* Search responses keep a memory's saved type in memoryType.
\* An OpenAI-compatible reply cut off at max\_tokens fails over to the next provider instead of being stored.
\* Index shards that no manifest names are reclaimed once.
\* The MCP graph stats resource no longer lists every node and edge.
\* The hourly session sweep skips session rows without an id.
\* Deleting a lesson or forgetting an observation also removes its facets.
\* Hook truncation no longer splits an emoji or other surrogate pair.
\* The Hermes project probe no longer inherits the worker's stdin, so it cannot hang.
\* A superseded memory gets a newer updatedAt, so mesh sync carries the change.
\* pi search includes recalled lessons and can read a full lesson by id. See [pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md).
\* Copilot CLI subagent reports keep their reply and are stored once.

## Bug fixes (cont. 1)

\* An empty server URL in the Claude Code plugin settings no longer hides AGENTMEMORY\_URL from your environment, and the plugin's URL and secret settings now reach the MCP server.
