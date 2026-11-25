---
title: "Set up Claude Code with Amazon Bedrock"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Set up Claude Code with Amazon Bedrock."
relates_to:
  - by-subject/bifrost/runbooks/bifrost-runbooks-claude-code-bedrock-2.md
---

# Set up Claude Code with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up Claude Code with Amazon Bedrock.

> Configure Bedrock model deployments in Bifrost and connect Claude Code end to end.

This runbook connects Claude Code to Claude models on Amazon Bedrock through Bifrost. It covers the Bifrost and Claude Code configuration only.

```text theme={null}
Claude Code model: bedrock/claude-sonnet-5
  -> Bifrost deployment: claude-sonnet-5
    -> Bedrock model ID: global.anthropic.claude-sonnet-5
```

## Choose the model mappings

In this guide, a deployment name is the stable alias that you configure on a Bifrost provider key. Claude Code sends that name to Bifrost; Bifrost replaces it with the corresponding Bedrock model ID before inference.

The following mappings are sample configurations based on the model IDs in the linked Amazon Bedrock model cards:

| Claude model | Bedrock global model ID (select region applicable to your policy) | Recommended Bifrost deployment name | Direct Claude Code model |
| - | - | - | - |
| Claude Opus 4.8 | global.anthropic.claude-opus-4-8 | claude-opus-4-8 | bedrock/claude-opus-4-8 |
| Claude Sonnet 5 | global.anthropic.claude-sonnet-5 | claude-sonnet-5 | bedrock/claude-sonnet-5 |
| Claude Sonnet 4.6 | global.anthropic.claude-sonnet-4-6 | claude-sonnet-4-6 | bedrock/claude-sonnet-4-6 |
| Claude Haiku 4.5 | global.anthropic.claude-haiku-4-5-20251001-v1:0 | claude-haiku-4-5-20251001 | bedrock/claude-haiku-4-5-2025-1001 |

Sources: [Claude Opus 4.8](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-4-8.html), [Claude Sonnet 5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5.html), [Claude Sonnet 4.6](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-6.html), and [Claude Haiku 4.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-4-5.html).

> [!NOTE]
>
> The recommended deployment names are Bifrost aliases and are required by claude code harness to make accurate inference calls. If you enable Claude Code gateway model discovery, however, each discovered name must begin with claude or anthropic.

## 1. Configure the Bedrock provider in Bifrost

In Bifrost, go to Models > Model Providers > AWS Bedrock, then add or edit the provider key that Claude Code will use.

Bifrost Deployments table showing deployment names mapped to provider model IDs

Map each Bifrost deployment name to its Bedrock model ID. Add only the models that you intend to expose to Claude Code.

> [!WARNING]
>
> Deployment mappings do not automatically expand a restricted provider key's model allowlist. If models is not *, include every deployment name in models exactly as it appears in deployments.

### Allow Claude Code headers

In Settings > Client Settings, set Allowed Headers to * or explicitly allow the headers Claude Code sends, including:

```text theme={null}
anthropic-beta, anthropic-dangerous-direct-browser-access, anthropic-version, authorization, content-type, user-agent, x-api-key
```

Keep anthropic-beta as an open value because Claude Code adds capability values over time.

## 2. Configure the virtual key

Create or edit the virtual key used by Claude Code:

1. Allow the bedrock provider.
2. Confirm the virtual key is active and has sufficient budget and rate limits.
