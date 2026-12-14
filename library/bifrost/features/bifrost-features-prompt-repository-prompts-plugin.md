---
title: "Prompts plugin"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Prompts plugin."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-repository-prompts-plugin-2.md
---

# Prompts plugin

> Source: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Prompts plugin.

> Use committed prompt templates from the Prompt Repository on inference requests via HTTP headers or custom resolvers.

## Overview

The Prompts plugin connects the [Prompt Repository](by-subject/bifrost/features/bifrost-features-prompt-repository-playground.md) to inference. It loads committed prompt versions from the config store and prepends their messages to Chat Completions and Responses requests. It also merges model parameters from the stored version with the incoming request (request values take precedence).

What it does:

* Resolves which prompt and version to apply per request (default: HTTP headers).
* Injects the version’s message history before the client’s messages.
* Applies the version’s model parameters as defaults, then overrides with whatever the client sent for the same parameters.

## Prerequisites

* Config store with Prompt Repository tables (typically PostgreSQL). File-backed config alone does not store prompts.
* Prompts authored and committed as versions in the UI or via the /api/prompt-repo/... HTTP API (see docs/openapi/openapi.yaml in the repository).
* A prompt ID (UUID) for each prompt you reference at runtime. You can read it from the repository API or the playground.

## How it works

```mermaid theme={null}
flowchart TB
    Client([Client]) --> Gateway[Bifrost HTTP]
    Gateway --> PreHook["HTTP transport pre-hook:<br/>copy x-bf-prompt-id / x-bf-prompt-version to context"]
    PreHook --> PreLLM["PreLLM hook:<br/>resolve version, merge params,<br/>prepend template messages"]
    PreLLM --> Provider[Provider]
```

1. Transport (HTTP): Incoming headers x-bf-prompt-id and x-bf-prompt-version are copied onto the Bifrost context (header name matching is case-insensitive).
2. Resolve: The plugin looks up the prompt and the requested version. If x-bf-prompt-version is omitted, the prompt’s latest committed version is used.
3. Parameters: Version model parameters are merged into the request; any field already set on the request wins.
4. Messages: Messages from the committed version are prepended to messages (chat) or input (responses). Your request body adds the user turn(s) after the template.

If the prompt ID is missing, the plugin does nothing and the request passes through unchanged.

## HTTP headers (gateway)

| Header | Required | Description |
| - | - | - |
| x-bf-prompt-id | Yes, to enable injection | UUID of the prompt in the repository. |
| x-bf-prompt-version | No | Integer version number (e.g. 3 for v3). If omitted, the latest committed version for that prompt is used. |

Invalid or unknown IDs / versions are logged as warnings; the request is not failed by the plugin (it proceeds without template injection).

> [!NOTE]
>
> On enterprise, a matching [prompt deployment](by-subject/bifrost/enterprise/bifrost-enterprise-prompt-deployments.md) selects the version server-side and overrides x-bf-prompt-version. The header is honoured only when no deployment matches.

## Example: Chat Completions

Use the same JSON body as a normal chat request. Only the headers select the template.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-prompt-id: YOUR-PROMPT-UUID" \
  -H "x-bf-vk: sk-bf-your-virtual-key" \
  -d '{
    "model": "openai/gpt-5.4",
    "messages": [
      {
        "role": "user",
        "content": "Tell me about Bifrost Gateway?"
      }
    ]
  }'
```

Commit Version with Stream enabled in the playground

When you commit a version from the playground, the model parameters (temperature, max tokens, etc.) are saved with it. These parameters are merged into the outgoing request, with client-supplied values taking precedence.

LLM log for the same request showing Type: Chat Stream

In Logs, that run shows the full conversation: the committed system template, your user message from the request body, and the assistant reply. The log also displays the Selected Prompt name and version number for easy traceability.

The provider receives the merged model parameters from both the prompt version and the client request, with the messages from the committed version prepended before the client’s messages.
