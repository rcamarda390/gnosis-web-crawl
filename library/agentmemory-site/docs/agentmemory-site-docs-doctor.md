---
title: "Doctor checks"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/doctor.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Doctor checks."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor-2.md
---

# Doctor checks

> Source: https://www.agent-memory.dev/docs/doctor.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Doctor checks.

> Every check that agentmemory doctor runs, what a failure means, and how to fix it.
npx @agentmemory/agentmemory doctor runs in two parts. First it reads the running server and prints a list of server checks. Then it runs a fixed list of diagnostics. Each diagnostic has an id, a fix, and more information.
| Command | Effect |
| - | - |
| doctor | For each failed diagnostic, asks you to fix, skip, show more information, or quit |
| doctor --all | Applies every automatic fix without prompts |
| doctor --dry-run | Shows what each fix would do. Changes nothing |
You cannot use --all and --dry-run together. Without a terminal, or with CI set, doctor does not prompt. It lists the fixes and tells you to run doctor --all. After a fix, doctor runs that one check again. Without --dry-run, the command exits with code 1 when a check still fails.

## Server checks

These checks read GET /agentmemory/health, GET /agentmemory/config/flags, and GET /agentmemory/graph/stats from the server at AGENTMEMORY\_URL (default http://localhost:3111). They report only. They do not fix anything. When AGENTMEMORY\_SECRET is set with a non-loopback http:// URL, doctor refuses up front and exits 1 without sending any request or running checks or repairs.
| Check | Fails when | What to do |
| - | - | - |
| Server reachable | The server does not answer | Start it with npx @agentmemory/agentmemory. The other server checks do not run |
| Health status | The health status is not healthy | Read agentmemory status for the alert |
| LLM provider | No LLM provider is chosen | Set AGENTMEMORY\_LLM\_PROVIDER and its key. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md). This is optional |
| Embedding provider | No embedding provider is chosen | Set EMBEDDING\_PROVIDER, for example local. This is optional |
| One line per feature flag | A feature flag is off | The line shows how to turn it on |
| Claude Code plugin hooks registered | The plugin is enabled but Claude Code did not load its hooks, or no Claude Code debug log exists | Reinstall the plugin and restart the session, or run claude --debug -p "x" once and run doctor again. The check is skipped when there is no Claude Code folder |
| Knowledge graph populated | The graph has no nodes, or its counts are not available | Run a session. For counts, run agentmemory graph-index status |

## env-missing

~/.agentmemory/.env does not exist. Without it, and without provider keys in the environment, no LLM features run and search is keyword only.
Fix: copies the bundled .env.example to ~/.agentmemory/.env, the same as agentmemory init.

## no-llm-provider-key

No LLM provider is chosen in .env or in the environment. The detail line names the problem:
\* A provider key is present, but AGENTMEMORY\_LLM\_PROVIDER is not set. A key alone never turns on LLM use.
\* AGENTMEMORY\_LLM\_PROVIDER names an unknown provider.
\* AGENTMEMORY\_LLM\_PROVIDER is set, but the key for that provider is missing.
Placeholder values count as missing. AGENTMEMORY\_ALLOW\_AGENT\_SDK=true needs no key and passes the check. When the key comes from your shell, the detail says that a daemon started elsewhere will not see it.
Fix: opens .env in $EDITOR. Set AGENTMEMORY\_LLM\_PROVIDER to anthropic, openai, gemini, openrouter, or minimax, and set that provider's key. This check fails on a keyless install by design. agentmemory works without an LLM; see [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).

## embedding-provider-not-chosen

A cloud embedding key is present but EMBEDDING\_PROVIDER is not set. Or EMBEDDING\_PROVIDER names a cloud provider whose key is missing.
Fix: opens .env in $EDITOR. Set EMBEDDING\_PROVIDER to local, openai, voyage, cohere, gemini, or openrouter. With no key and no EMBEDDING\_PROVIDER, this check passes.
