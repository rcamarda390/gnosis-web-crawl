---
title: "Bifrost CLI"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/getting-started.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost CLI."
relates_to:
---

# Bifrost CLI

> Source: https://docs.getbifrost.ai/quickstart/cli/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost CLI.

> Install Bifrost CLI, understand OSS and Enterprise capabilities and credential types, and choose a setup path.

Bifrost CLI is both:

* a launcher for coding agents (Claude Code, Codex CLI, Gemini CLI, and OpenCode) that routes them through Bifrost; and
* a scriptable client for Bifrost inference, user-scoped usage, and management APIs.

Running bifrost with no command opens the interactive launcher. Every other command works directly from a shell or CI job.

## OSS and Enterprise at a glance

| Capability | OSS | Enterprise |
| - | - | - |
| Contexts, launcher, and coding-agent launches | Yes | Yes |
| Inference with a virtual key | Yes | Yes |
| Inference as the signed-in user (Enterprise SSO) | No | Yes |
| bifrost usage (personal budgets, rate limits, top models) | No | Yes, with SSO |
| Management authentication | Dashboard username and password | Scoped management API key |
| Core management commands (providers, credentials, virtual-keys, teams, customers, routing-rules, logs, …) | Yes | Yes |
| Enterprise management commands (users, roles, business-units, access-profiles, management-keys, guardrails, devices, edge, audit-logs, …) | No | Yes |

Run bifrost resources list to see every resource command. Descriptions of Enterprise-only resources start with "Enterprise".

## Credential types

Bifrost separates inference credentials from management credentials. Each context stores its own set, so a credential for one environment is never sent to another.

| Credential | Edition | Used for | How to set it |
| - | - | - | - |
| Virtual key (sk-bf-*) | OSS and Enterprise | Inference and coding agents | bifrost auth set-virtual-key |
| Enterprise SSO session | Enterprise | Inference and coding agents as the signed-in user; assigned-key discovery; bifrost usage | bifrost auth login |
| Management API key (bfst-*) | Enterprise | Administrative commands, limited to the key's scopes | bifrost auth set-management-key |
| Dashboard session | OSS | Administrative commands on a gateway protected by dashboard username and password | bifrost auth login --username |

> [!WARNING]
>
> Enterprise SSO does not authorize management APIs. Administrative commands always need a management API key, even after bifrost auth login.

When a context has both an SSO session and a virtual key, the CLI sends one inference credential: the SSO session for harnesses that support it, otherwise the virtual key. When both a management API key and a dashboard session are stored, the management API key is used.

## Install the CLI

1. Run the installer

Node.js 18 or later is required.

```bash theme={null}
npx -y @maximhq/bifrost-cli
```

The installer downloads the binary for your platform, verifies its SHA-256 checksum when one is published, and installs it to ~/.bifrost/bin/bifrost. On macOS and Linux it offers to add ~/.bifrost/bin to your shell PATH. On Windows, add %USERPROFILE%\.bifrost\bin to PATH yourself.

To install a specific release, pass its tag:

```bash theme={null}
npx -y @maximhq/bifrost-cli --cli-version <version>   # for example v1.2.3
```

To update an existing installation later, run bifrost update.

2. Verify the installation

Open a new terminal and run:

```bash theme={null}
bifrost version
bifrost auth --help
```

bifrost version prints the version and commit. bifrost auth --help lists the authentication actions.

## Choose your setup

> [card] [OSS setup](by-subject/bifrost/quickstart/bifrost-quickstart-cli-oss-setup.md)
>
> Connect to an open-source gateway with a virtual key.

> [card] [Enterprise setup](by-subject/bifrost/quickstart/bifrost-quickstart-cli-enterprise-setup.md)
>
> Sign in with SSO and add a management API key.

Then continue with [contexts](by-subject/bifrost/quickstart/bifrost-quickstart-cli-contexts.md), [coding agents](by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md), and [commands](by-subject/bifrost/quickstart/bifrost-quickstart-cli-commands.md).
