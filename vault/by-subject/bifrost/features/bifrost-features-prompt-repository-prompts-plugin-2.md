---
title: "Prompts plugin: Example: Chat Completions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompts plugin: Example: Chat Completions."
relates_to: ["bifrost-features-prompt-repository-prompts-plugin", "bifrost-features-prompt-repository-prompts-plugin-3"]
---

# Prompts plugin

> Source: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompts plugin: Example: Chat Completions.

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

<img src="https://mintcdn.com/bifrost/f06bOomRTQ9qdutB/media/prompt-plugin-version-commit.png?fit=max&auto=format&n=f06bOomRTQ9qdutB&q=85&s=12abe58ff9fb92db90e7c6b1d06fd844" alt="Commit Version with Stream enabled in the playground" width="2482" height="1876" data-path="media/prompt-plugin-version-commit.png" />

When you commit a version from the playground, the model parameters (temperature, max tokens, etc.) are saved with it. These parameters are merged into the outgoing request, with client-supplied values taking precedence.

<img src="https://mintcdn.com/bifrost/f06bOomRTQ9qdutB/media/prompt-plugin-llm-log.png?fit=max&auto=format&n=f06bOomRTQ9qdutB&q=85&s=23819aaeb3afda2872493c132c55dc5e" alt="LLM log for the same request showing Type: Chat Stream" width="2482" height="1876" data-path="media/prompt-plugin-llm-log.png" />

In **Logs**, that run shows the full conversation: the committed **system** template, your **user** message from the request body, and the assistant reply. The log also displays the **Selected Prompt** name and version number for easy traceability.

The provider receives the merged model parameters from both the prompt version and the client request, with the messages from the committed version prepended before the client’s messages.

***

## Example: Responses API

```bash theme={null}
curl -X POST http://localhost:8080/v1/responses \
  -H "Content-Type: application/json" \
  -H "x-bf-prompt-id: YOUR-PROMPT-UUID" \
  -H "x-bf-prompt-version: 4" \
  -H "x-bf-vk: sk-bf-your-virtual-key" \
  -d '{
    "model": "openai/gpt-5-nano-2025-08-07",
    "input": "What is Pale Blue Dot?"
  }'
```

***

## Streaming

Streaming is controlled entirely by the client request. If you want streaming, set `"stream": true` in the request body. The plugin merges model parameters from the committed version (request values take precedence), but does **not** override the transport-level streaming mode.

***

## Cache and updates

The plugin keeps an in-memory cache of prompts and versions (loaded with a small number of store queries at startup). When you create, update, or delete prompts or versions through the **gateway APIs**, the server **reloads** that cache so new commits are visible without a full process restart.

***

## Go SDK and custom resolution

For embedded Bifrost (Go SDK), register the plugin with `prompts.Init` and a **config store** that implements the prompt tables API. The default resolver reads the same logical keys from `BifrostContext`:

* `prompts.PromptIDKey` (`x-bf-prompt-id`)
* `prompts.PromptVersionKey` (`x-bf-prompt-version`)

Set them on the context you pass to `ChatCompletion` / `Responses` if you are not going through the HTTP transport hooks.

For advanced routing (for example, choosing a prompt from governance metadata), implement `prompts.PromptResolver` and use **`prompts.InitWithResolver`**. The interface is:

```go theme={null}
type PromptResolver interface {
    Resolve(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (promptID string, versionNumber int, err error)
}
```

Return an empty `promptID` to skip injection for a request. Return `versionNumber == 0` to use the prompt's **latest** committed version; any positive integer selects that specific version.

After injection, the plugin sets the following context keys (read by the logging plugin to populate log fields):

* `schemas.BifrostContextKeySelectedPromptID` - UUID of the applied prompt
* `schemas.BifrostContextKeySelectedPromptName` - Display name of the prompt
* `schemas.BifrostContextKeySelectedPromptVersion` - Version number as a string (e.g. `"3"`)

***
