---
title: "Claude Code"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-2.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code.

> Route Claude Code through Bifrost with a static virtual key or dynamically issued credentials, then verify that every request is governed by Bifrost.

[Claude Code](https://code.claude.com/docs/en/overview) connects to Bifrost through Bifrost's Anthropic-compatible endpoint. Claude Code treats Bifrost as an [LLM gateway](https://code.claude.com/docs/en/llm-gateway): it sends every model request to ANTHROPIC_BASE_URL with a Bifrost credential instead of an Anthropic login.

Tested on Claude Code versions:

| Version | Released |
| - | - |
| 2.1.212 | 2026-07-17 |
| 2.1.143 | 2026-05-15 |
| 2.1.132 | 2026-05-06 |
| 2.1.131 | 2026-05-06 |
| 2.1.129 | 2026-05-05 |
| 2.1.128 | 2026-05-04 |

## Before you begin

You need:

* Claude Code installed. See [Set up Claude Code](https://code.claude.com/docs/en/setup).
* The Bifrost gateway URL. Claude Code uses the /anthropic path, for example https://bifrost.example.com/anthropic.
* A Bifrost credential that allows the models you plan to use:
  * Virtual key (OSS and Enterprise): a sk-bf-* key. A new virtual key with no provider configuration denies all providers, so confirm the key allows your model.
  * Enterprise SSO (Enterprise): a user provisioned through [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) with an assigned access profile or virtual key.

## Choose a setup

| Setup | Credential | Best for | Refresh |
| - | - | - | - |
| Launch through Bifrost CLI | Virtual key or Enterprise SSO | Fastest start; nothing written to Claude settings | Automatic |
| Static virtual key | Virtual key in ANTHROPIC_AUTH_TOKEN | OSS, CI, and personal use | Manual rotation |
| Claude subscription | claude.ai login, plus a virtual key in x-bf-vk | Subscription billing with Bifrost governance | Managed by Claude Code |
| Dynamic credentials | Output of an apiKeyHelper command | Enterprise rollouts, rotating or short-lived credentials | Claude Code re-runs the helper |
| Sign in with /login | Short-lived token bound to a virtual key or account, issued after a browser sign-in | Rollouts where admins deploy managed settings and developers should never handle a key | Claude Code refreshes silently |

> [!TIP]
>
> For enterprise developers, use dynamic credentials with Bifrost CLI SSO. Each request is attributed to the signed-in user, no long-lived secret is stored in Claude Code settings, and expired sessions refresh automatically.

> [!NOTE]
>
> Signing in with your identity provider (Enterprise): to have users authenticate with their work account instead of a virtual key, run Code sessions in Claude Desktop on 3P. Its configuration covers Code sessions as well as Chat and Cowork. See [Claude Desktop: Authenticate with SSO](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-desktop.md).

## Launch through Bifrost CLI

[Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md) starts Claude Code with the gateway URL, credential, and model already set for that session. It does not modify ~/.claude/settings.json.

```bash theme={null}
bifrost context add production --base-url https://bifrost.example.com --use

# Enterprise: sign in with SSO
bifrost auth login

# OSS or Enterprise: store a virtual key instead
printf '%s\n' "$BIFROST_VIRTUAL_KEY" | bifrost auth set-virtual-key --stdin

bifrost claude --model anthropic/claude-sonnet-4-6
```

With Enterprise SSO, Bifrost CLI passes Claude Code a temporary --settings file whose apiKeyHelper runs bifrost auth print-token. The token is never written to Claude settings, and the temporary file is removed when Claude Code exits. With a virtual key, the key is set in the child process environment only.

See [Coding harness integrations](by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md) for model selection, persistent configuration, and removal.
