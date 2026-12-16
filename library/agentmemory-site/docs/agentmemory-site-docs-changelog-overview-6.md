---
title: "agentmemory changelog and release notes: Bug fixes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Bug fixes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-5.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-7.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Bug fixes.

## Bug fixes

\* Search no longer caps saved memories at three per query, and evicted memories leave the search indexes.
\* \*\*Cursor subagent reports keep their type and reply.\*\* When a Cursor subagent finishes, agentmemory now records which subagent ran and its final summary. See [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md).
\* \*\*Vector recovery finds older gaps.\*\* If an index was only partly embedded, startup now detects older records that still lack vectors and shows them as pending work. With AGENTMEMORY\_VECTOR\_BACKFILL=all, recovery covers the whole store instead of only recent records. See [Durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
\* PreToolUse context reaches the model, and enrichment is scoped to the current project.
\* Captured text is redacted before it is cut to length, and compound secret key names are redacted.
\* Placeholder keys such as sk-... count as unset. A success clears the circuit breaker, and content-filter rejections no longer open it.
\* The stdio MCP server waits 190 seconds for proxied calls, so long consolidate and reflect calls finish.
\* agentmemory connect honors CLAUDE\_CONFIG\_DIR.
\* Fresh installs retry the engine download on network errors.
\*\*November 4, 2026\*\*
agentmemory now sends nothing to an outside AI provider until you choose one, and hooks never send data to a remote server over plain HTTP. Native Windows works without manual engine setup, startup no longer loses its search index to a slow state worker, and recall improves for scoped searches and for Chinese, Japanese, and Korean text.

## Upgrade notes

\* \*\*Choose your LLM provider explicitly.\*\* A provider key alone no longer turns on LLM summaries, compression, consolidation, or reflection. Add AGENTMEMORY\_LLM\_PROVIDER=anthropic (or openai, gemini, openrouter, minimax) next to the key in ~/.agentmemory/.env. Startup, agentmemory doctor, agentmemory status, and the viewer print the exact line when a key is present without a choice. The setup wizard writes it for you. The Claude subscription fallback stays a separate opt-in with AGENTMEMORY\_ALLOW\_AGENT\_SDK=true. See [LLM provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* \*\*Choose your embedding provider explicitly.\*\* Cloud embeddings run only when EMBEDDING\_PROVIDER names the provider. With it unset, search uses BM25 and the graph. See [Embedding provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
\* \*\*OPENAI\_API\_KEY\_FOR\_LLM is removed.\*\* For OpenAI embeddings without OpenAI LLM calls, set EMBEDDING\_PROVIDER=openai and leave AGENTMEMORY\_LLM\_PROVIDER unset or set to another provider.
\* \*\*Hooks require HTTPS off this machine.\*\* With a remote http:// AGENTMEMORY\_URL, hooks send nothing and drop the capture. Put TLS in front of a remote server. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* \*\*PreCompact follows the injection flag.\*\* The PreCompact hook prints stored memory only with AGENTMEMORY\_INJECT\_CONTEXT=true, the same gate as SessionStart and PreToolUse.
\* \*\*Claude Code plugin settings.\*\* The plugin asks for an optional server URL and secret, and no longer reads AGENTMEMORY\_SECRET from your environment. Enter a remote server's secret in the plugin settings. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).

## Upgrade notes (cont. 1)

\* \*\*Claude Code 2.1.139 or later.\*\* The Claude Code plugin and agentmemory connect claude-code --with-hooks now run hooks in exec form, which needs Claude Code 2.1.139 or later. Paths with spaces or special characters no longer break hooks. See [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md).
\* \*\*Devin plugin\*\* no longer forwards AGENTMEMORY\_SECRET from your environment. See [Devin](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-devin.md).
