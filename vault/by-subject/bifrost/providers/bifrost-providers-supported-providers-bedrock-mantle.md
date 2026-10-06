---
title: "AWS Bedrock Mantle"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock-mantle.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock Mantle."
relates_to: ["bifrost-providers-supported-providers-bedrock-mantle-2"]
---

# AWS Bedrock Mantle

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock-mantle.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock Mantle.

> AWS Bedrock Mantle provider - a single endpoint serving Claude (native Anthropic Messages) and OpenAI-family / Gemma models (OpenAI-compatible), with AWS SigV4 or API-key auth

## Overview

**Bedrock Mantle** is a single AWS endpoint, served on the `bedrock-mantle.{region}.api.aws` host, that exposes a broad model catalog through two surfaces:

* **Native Anthropic Messages API** (`/anthropic/v1/messages`) for Claude models.
* **OpenAI-compatible API** (`/v1/...` or `/openai/v1/...`) for OpenAI-family (`gpt-*`), Gemma, and other open models.

Bifrost dispatches each request to the correct surface automatically based on the model family — you address the provider the same way regardless: `bedrock_mantle/<model>`.

<Note>
  Bedrock Mantle is distinct from the [Bedrock](./bedrock) provider, which uses the Converse / InvokeModel APIs on `bedrock-runtime`. Mantle is its own provider with its own credentials block (`bedrock_mantle_key_config`).
</Note>

## Model IDs

Mantle model IDs are sent **verbatim** to the endpoint and differ from the Converse IDs used by the Bedrock provider — there is **no cross-region prefix** (`global.`/`us.`) and **no version suffix** (`-v1:0`):

| Surface | Format | Examples |
| - | - | - |
| Native Anthropic (Claude) | `anthropic.{model}` | `anthropic.claude-opus-4-8`, `anthropic.claude-haiku-4-5` |
| OpenAI-compatible | `openai.{model}` / `google.{model}` / … | `openai.gpt-oss-120b`, `openai.gpt-5.5`, `google.gemma-4-31b` |

You can discover the exact IDs your account serves with a **list-models** request (the `/v1/models` catalog). An optional leading `region/` prefix may be used to address a specific region per request (e.g. `bedrock_mantle/us-west-2/anthropic.claude-opus-4-8`).

## Supported Operations

| Operation | Supported |
| - | - |
| Chat Completions (+ streaming) | ✅ |
| Responses API (+ streaming) | ✅ |
| Tool calling (+ streaming) | ✅ |
| Vision (image input, Claude) | ✅ |
| Reasoning / extended thinking (Claude) | ✅ |
| Structured outputs | ✅ |
| Prompt caching (Claude) | ✅ |
| List models | ✅ |
| Count tokens (Claude only) | ✅ |
| Text completion, embeddings, batch, files, images, audio, rerank | ❌ |

Count tokens uses the native-Anthropic `/anthropic/v1/messages/count_tokens` path, so it is available for Claude models only - `gpt-*` and Gemma models return an unsupported-operation error. This path is the only way to count tokens for Claude models that ship cross-Region-inference-only on `bedrock-runtime` and therefore have no regional endpoint for the Bedrock `CountTokens` API. See the AWS guide on [counting tokens on the bedrock-mantle endpoint](https://docs.aws.amazon.com/bedrock/latest/userguide/count-tokens.html#count-tokens-mantle).

For Claude models, request/response handling (beta headers, cache control, reasoning, message conversion) follows the same rules as the [Bedrock provider's Anthropic behavior](./bedrock) — refer to that page for the deep parameter mapping.

***

## Setup & Configuration

Bedrock Mantle authenticates with **AWS SigV4** (the `bedrock-mantle` signing service) or an optional **Bearer API key**. A `region` is **required** on the key config (there is no default).

## 1. SigV4 — Explicit Credentials

<CodeGroup>
  ```json config.json theme={null}
  {
    "providers": {
      "bedrock_mantle": {
        "keys": [
          {
            "name": "mantle-static",
            "value": "",
            "models": ["*"],
            "weight": 1.0,
            "bedrock_mantle_key_config": {
              "region": "us-east-1",
              "access_key": "env.AWS_ACCESS_KEY_ID",
              "secret_key": "env.AWS_SECRET_ACCESS_KEY",
              "session_token": "env.AWS_SESSION_TOKEN"
            }
          }
        ]
      }
    }
  }
  ```
</CodeGroup>

`session_token` is optional (only needed for temporary credentials).
