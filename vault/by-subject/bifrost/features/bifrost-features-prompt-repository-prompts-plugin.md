---
title: "Prompts plugin"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompts plugin."
relates_to: ["bifrost-features-prompt-repository-prompts-plugin-2"]
---

# Prompts plugin

> Source: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompts plugin.

> Use committed prompt templates from the Prompt Repository on inference requests via HTTP headers or custom resolvers.

## Overview

The **Prompts** plugin connects the [Prompt Repository](/features/prompt-repository/playground) to inference. It loads committed prompt versions from the config store and **prepends** their messages to **Chat Completions** and **Responses** requests. It also **merges model parameters** from the stored version with the incoming request (request values take precedence).

**What it does:**

* Resolves which prompt and version to apply per request (default: HTTP headers).
* Injects the version’s message history **before** the client’s messages.
* Applies the version’s `model` parameters as defaults, then overrides with whatever the client sent for the same parameters.

***

## Prerequisites

* **Config store** with Prompt Repository tables (typically **PostgreSQL**). File-backed config alone does not store prompts.
* Prompts authored and **committed as versions** in the UI or via the `/api/prompt-repo/...` HTTP API (see `docs/openapi/openapi.yaml` in the repository).
* A **prompt ID** (UUID) for each prompt you reference at runtime. You can read it from the repository API or the playground.

***

## How it works

```mermaid theme={null}
flowchart TB
    Client([Client]) --> Gateway[Bifrost HTTP]
    Gateway --> PreHook["HTTP transport pre-hook:<br/>copy x-bf-prompt-id / x-bf-prompt-version to context"]
    PreHook --> PreLLM["PreLLM hook:<br/>resolve version, merge params,<br/>prepend template messages"]
    PreLLM --> Provider[Provider]
```

1. **Transport (HTTP):** Incoming headers `x-bf-prompt-id` and `x-bf-prompt-version` are copied onto the Bifrost context (header name matching is case-insensitive).
2. **Resolve:** The plugin looks up the prompt and the requested version. If **`x-bf-prompt-version` is omitted**, the prompt’s **latest committed version** is used.
3. **Parameters:** Version `model` parameters are merged into the request; any field already set on the request wins.
4. **Messages:** Messages from the committed version are **prepended** to `messages` (chat) or `input` (responses). Your request body adds the user turn(s) after the template.

If the prompt ID is missing, the plugin does nothing and the request passes through unchanged.

***

## HTTP headers (gateway)

| Header | Required | Description |
| - | - | - |
| `x-bf-prompt-id` | Yes, to enable injection | UUID of the prompt in the repository. |
| `x-bf-prompt-version` | No | **Integer version number** (e.g. `3` for v3). If omitted, the **latest** committed version for that prompt is used. |

Invalid or unknown IDs / versions are logged as warnings; the request is **not** failed by the plugin (it proceeds without template injection).

<Note>
  On enterprise, a matching [prompt deployment](/enterprise/prompt-deployments) selects the version server-side and overrides `x-bf-prompt-version`. The header is honoured only when no deployment matches.
</Note>

***
