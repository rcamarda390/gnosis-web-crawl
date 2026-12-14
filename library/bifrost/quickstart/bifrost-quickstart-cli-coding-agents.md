---
title: "Coding agents"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Coding agents."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents-2.md
---

# Coding agents

> Source: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Coding agents.

> Launch Claude Code, Codex CLI, OpenCode, and Gemini CLI through Bifrost with a virtual key or Enterprise SSO, persist or remove their configuration, and verify requests reach Bifrost.

Bifrost CLI starts coding agents with the gateway URL, credential, and model of the current [context](by-subject/bifrost/quickstart/bifrost-quickstart-cli-contexts.md). Set up a context and a credential first with [OSS setup](by-subject/bifrost/quickstart/bifrost-quickstart-cli-oss-setup.md) or [Enterprise setup](by-subject/bifrost/quickstart/bifrost-quickstart-cli-enterprise-setup.md).

## Supported agents

| Harness | Gateway path | Enterprise SSO | Virtual key | bifrost configure | Session refresh |
| - | - | - | - | - | - |
| Claude Code (claude) | /anthropic | Yes | Yes | Yes | Automatic, through a temporary token helper |
| Codex CLI (codex) | /openai/v1 | Yes | Yes | Yes | Restart Codex after the token expires |
| OpenCode (opencode) | /openai/v1 | Yes | Yes | Yes | Restart OpenCode after the token expires |
| Gemini CLI (gemini) | /genai | No | Yes | Yes | Not applicable |

If a harness is not installed, the interactive launcher offers to install it and asks for confirmation first.

## Launch a harness

> [tab] Interactive launcher
>
> ```bash theme={null}
> bifrost
> ```
>
> Choose the context, harness, and model. On Enterprise, the Enterprise SSO row signs you in or out without leaving the launcher. When the harness exits, the launcher returns to the chooser. bifrost launch --tabs runs several harnesses in one terminal, with some rendering differences from native mode.

> [tab] Direct launch
>
> ```bash theme={null}
> bifrost claude --model anthropic/claude-sonnet-4-6
> bifrost codex --model openai/gpt-5
> bifrost opencode --model openai/gpt-5
> bifrost gemini --model gemini/gemini-2.5-pro
> ```
>
> bifrost run <harness> is equivalent. Other arguments pass through to the harness, for example bifrost claude --resume or bifrost codex exec "summarize this repository". Use -- before harness flags that clash with Bifrost flags.

Before the harness starts, the CLI prints the endpoint, credential type (Enterprise SSO or virtual key), and the equivalent harness command. Launches change only the child process environment and temporary files:

* Claude Code receives the gateway URL and model. With SSO, it also receives a temporary --settings file whose apiKeyHelper runs bifrost auth print-token; the file is removed when Claude Code exits.
* Codex CLI runs with a temporary CODEX_HOME containing a copy of your config.toml plus a bifrost provider. The temporary home, including that session's history, is removed when Codex exits.
* OpenCode receives an owner-readable temporary provider configuration that is removed when OpenCode exits.
* Inherited provider credentials such as ANTHROPIC_API_KEY or OPENAI_API_KEY are removed from the child environment so they cannot override the Bifrost credential.
