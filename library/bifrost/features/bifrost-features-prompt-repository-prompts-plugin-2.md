---
title: "Prompts plugin: Example: Responses API"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Prompts plugin: Example: Responses API."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-repository-prompts-plugin.md
---

# Prompts plugin

> Source: https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Prompts plugin: Example: Responses API.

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

## Streaming

Streaming is controlled entirely by the client request. If you want streaming, set "stream": true in the request body. The plugin merges model parameters from the committed version (request values take precedence), but does not override the transport-level streaming mode.

## Cache and updates

The plugin keeps an in-memory cache of prompts and versions (loaded with a small number of store queries at startup). When you create, update, or delete prompts or versions through the gateway APIs, the server reloads that cache so new commits are visible without a full process restart.

## Go SDK and custom resolution

For embedded Bifrost (Go SDK), register the plugin with prompts.Init and a config store that implements the prompt tables API. The default resolver reads the same logical keys from BifrostContext:

* prompts.PromptIDKey (x-bf-prompt-id)
* prompts.PromptVersionKey (x-bf-prompt-version)

Set them on the context you pass to ChatCompletion / Responses if you are not going through the HTTP transport hooks.

For advanced routing (for example, choosing a prompt from governance metadata), implement prompts.PromptResolver and use prompts.InitWithResolver. The interface is:

```go theme={null}
type PromptResolver interface {
    Resolve(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (promptID string, versionNumber int, err error)
}
```

Return an empty promptID to skip injection for a request. Return versionNumber == 0 to use the prompt's latest committed version; any positive integer selects that specific version.

After injection, the plugin sets the following context keys (read by the logging plugin to populate log fields):

* schemas.BifrostContextKeySelectedPromptID - UUID of the applied prompt
* schemas.BifrostContextKeySelectedPromptName - Display name of the prompt
* schemas.BifrostContextKeySelectedPromptVersion - Version number as a string (e.g. "3")

## Related

* [Playground](by-subject/bifrost/features/bifrost-features-prompt-repository-playground.md) - create folders, prompts, sessions, and committed versions.
* [Prompt Deployments](by-subject/bifrost/enterprise/bifrost-enterprise-prompt-deployments.md) - enterprise server-side version selection with CEL rules and traffic splits.
* [Writing Go plugins](by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md) - plugin interfaces and lifecycle.
* Built-in plugin name in code: prompts (github.com/maximhq/bifrost/plugins/prompts).
