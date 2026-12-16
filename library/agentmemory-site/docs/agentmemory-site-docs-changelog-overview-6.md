---
title: "agentmemory changelog and release notes: Upgrade notes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Upgrade notes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-5.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-7.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Upgrade notes.

## Upgrade notes

* Choose your LLM provider explicitly. A provider key alone no longer turns on LLM summaries, compression, consolidation, or reflection. Add AGENTMEMORY_LLM_PROVIDER=anthropic (or openai, gemini, openrouter, minimax) next to the key in ~/.agentmemory/.env. Startup, agentmemory doctor, agentmemory status, and the viewer print the exact line when a key is present without a choice. The setup wizard writes it for you. The Claude subscription fallback stays a separate opt-in with AGENTMEMORY_ALLOW_AGENT_SDK=true. See [LLM provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
* Choose your embedding provider explicitly. Cloud embeddings run only when EMBEDDING_PROVIDER names the provider. With it unset, search uses BM25 and the graph. See [Embedding provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
* OPENAI_API_KEY_FOR_LLM is removed. For OpenAI embeddings without OpenAI LLM calls, set EMBEDDING_PROVIDER=openai and leave AGENTMEMORY_LLM_PROVIDER unset or set to another provider.
* Hooks require HTTPS off this machine. With a remote http:// AGENTMEMORY_URL, hooks send nothing and drop the capture. Put TLS in front of a remote server. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
* PreCompact follows the injection flag. The PreCompact hook prints stored memory only with AGENTMEMORY_INJECT_CONTEXT=true, the same gate as SessionStart and PreToolUse.
* Claude Code plugin settings. The plugin asks for an optional server URL and secret, and no longer reads AGENTMEMORY_SECRET from your environment. Enter a remote server's secret in the plugin settings. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).

## Upgrade notes (cont. 1)

* Claude Code 2.1.139 or later. The Claude Code plugin and agentmemory connect claude-code --with-hooks now run hooks in exec form, which needs Claude Code 2.1.139 or later. Paths with spaces or special characters no longer break hooks. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).
* Devin plugin no longer forwards AGENTMEMORY_SECRET from your environment. See [Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md).

## New features

* Windows installs the engine for you. The first start downloads the pinned iii zip, checks its SHA-256, and extracts it without prompting. See [Windows and WSL](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
* MCP tool annotations. Every tool is marked read-only, destructive, or open-world so clients can ask before changes. See [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
* memory_lesson_save accepts sourceIds to record where a lesson came from.
* MCP shim crash log. The stdio shim writes unexpected exits to mcp-crash.log in the data directory and saves its fallback store before it exits. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).
* Privacy policy. What agentmemory stores, where, for how long, and how to delete it: [agent-memory.dev/privacy](by-subject/agentmemory-site/general/agentmemory-site-privacy.md).
* Official Codex listing. Agent Memory's skills are in the [OpenAI plugin directory](https://chatgpt.com/plugins/plugins_6ac50a1b89948191906ff15c72357972); pair them with agentmemory connect codex. See [Codex CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md).
* Official Hermes and OpenClaw listings. Install from the [Hermes plugin catalog](https://hermes-agent.nousresearch.com/marketplace/agentmemory) with hermes plugins install agentmemory, or from [ClawHub](https://clawhub.ai/plugins/agentmemory) with openclaw plugins install clawhub:agentmemory. See [Hermes](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) and [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md).
* Docker Hub image. Each release publishes ghumarerohit/agentmemory:<version> and latest for linux/amd64 and linux/arm64. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
